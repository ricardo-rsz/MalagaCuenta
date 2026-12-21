import re
import unicodedata

import pandas as pd

from config.settings import CACHE_DIR, CONTRACT_QUARTERS, CONTRACT_SEARCH_TERMS
from data.api.ckan_client import CKANClient


def normalize_text(text):
    """Normalize text before comparing CKAN titles."""
    text = unicodedata.normalize("NFKD", str(text))
    return text.encode("ascii", "ignore").decode("ascii").lower()


def quarter_matches(title, quarter):
    """Check whether a title identifies the requested quarter."""
    title = normalize_text(title)
    pattern = (
        rf"(?<!\d){quarter}"
        rf"(?:er|o|ro|º)?"
        rf"(?![a-z0-9])"
    )
    return bool(re.search(pattern, title))


def is_xlsx_resource(resource):
    """Return True when the CKAN resource points to an XLSX file."""
    resource_format = str(resource.get("format", "")).upper()
    resource_url = str(resource.get("url", "")).lower()
    return resource_format == "XLSX" or resource_url.split("?")[0].endswith(".xlsx")


def find_contract_resource(client, contract_type, year, quarter):
    """Find the matching XLSX resource in the CKAN catalogue."""
    search_term = CONTRACT_SEARCH_TERMS.get(contract_type)
    if search_term is None:
        raise ValueError(f"Unknown contract type: {contract_type}")

    query = f"{search_term} {year}"
    packages = client.search_packages(query)
    matches = []
    normalized_search_term = normalize_text(search_term)
    normalized_year = str(year)

    # Filter packages by type, year, and quarter before checking resources.
    for package in packages:
        title = package.get("title", "")
        normalized_title = normalize_text(title)
        if (
            normalized_search_term not in normalized_title
            or normalized_year not in normalized_title
            or not quarter_matches(title, quarter)
        ):
            continue

        for resource in package.get("resources", []):
            if is_xlsx_resource(resource):
                matches.append((package, resource))

    if not matches:
        raise LookupError(
            "No XLSX resource found for "
            f"{contract_type}, {year}, quarter {quarter}."
        )

    if len(matches) > 1:
        print(
            "Warning: several XLSX resources found. "
            "Using the most recently modified dataset."
        )
        matches.sort(
            key=lambda item: (
                item[0].get("metadata_modified", ""),
                item[1].get("last_modified", "")
            ),
            reverse=True
        )

    return matches[0]


def fetch_contracts(contract_type, year=2026, quarters=CONTRACT_QUARTERS):
    """Download contract datasets and load every Excel worksheet."""
    client = CKANClient()
    results = {}

    # Process each requested quarter independently.
    for quarter in quarters:
        print(f"\nSearching {contract_type}: {year}, quarter {quarter}")
        package, resource = find_contract_resource(client, contract_type, year, quarter)
        resource_id = resource.get("id")
        if resource_id:
            resource = client.get_resource(resource_id)

        resource_url = resource.get("url")
        if not resource_url:
            raise ValueError(f"No URL found for: {package.get('title')}")

        file_name = f"{contract_type}_{year}_q{quarter}.xlsx"
        file_path = CACHE_DIR / "contracts" / contract_type / file_name
        print(f"Downloading: {package.get('title')}")
        client.download_url(resource_url, file_path)

        # Read every worksheet with text values to preserve identifiers and codes.
        worksheets = pd.read_excel(
            file_path,
            sheet_name=None,
            dtype=str,
            keep_default_na=False,
            engine="openpyxl"
        )

        dataset_name = f"{contract_type}_{year}_q{quarter}"
        results[dataset_name] = {
            "title": package.get("title"),
            "file": file_path,
            "sheets": worksheets
        }

        # Report the size of each loaded worksheet.
        for sheet_name, dataframe in worksheets.items():
            print(f"Sheet: {sheet_name} | Records: {len(dataframe)}")

    return results


if __name__ == "__main__":
    print("Starting contract data retrieval...")
    formalized = fetch_contracts("formalized")
    minor = fetch_contracts("minor")
    print("\nContract retrieval completed.")
    print(f"Formalized datasets: {len(formalized)}")
    print(f"Minor contract datasets: {len(minor)}")
