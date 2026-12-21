import re
import unicodedata
import pandas as pd
from config.settings import CACHE_DIR, CONTRACT_QUARTERS, CONTRACT_SEARCH_TERMS
from data.api.ckan_client import CKANClient

def normalize_text(text):
    """
    Normalize text to simplify dataset searches.
    """

    text = unicodedata.normalize(
        "NFKD",
        str(text)
    )

    return (
        text.encode("ascii", "ignore")
        .decode("ascii")
        .lower()
    )


def quarter_matches(title, quarter):
    """
    Check whether a dataset title belongs
    to the requested quarter.
    """

    title = normalize_text(title)

    pattern = (
        rf"(?<!\d){quarter}"
        rf"(?:er|o|ro|º)?"
        rf"(?![a-z0-9])"
    )

    return bool(re.search(pattern, title))


def find_contract_resource(
    client,
    contract_type,
    year,
    quarter
):
    """
    Search the CKAN catalogue and find
    the XLSX resource for a contract dataset.
    """

    search_term = CONTRACT_SEARCH_TERMS.get(
        contract_type
    )

    if search_term is None:
        raise ValueError(
            f"Unknown contract type: {contract_type}"
        )

    query = f"{search_term} {year}"

    packages = client.search_packages(query)

    matching_packages = []

    for package in packages:

        title = package.get("title", "")

        normalized_title = normalize_text(title)

        if normalize_text(search_term) not in normalized_title:
            continue

        if str(year) not in normalized_title:
            continue

        if not quarter_matches(title, quarter):
            continue

        for resource in package.get("resources", []):

            resource_format = str(
                resource.get("format", "")
            ).upper()

            resource_url = resource.get("url", "")

            if (
                resource_format == "XLSX"
                or resource_url.lower().split("?")[0].endswith(".xlsx")
            ):

                matching_packages.append(
                    (package, resource)
                )

    if not matching_packages:

        raise LookupError(
            "No XLSX resource found for "
            f"{contract_type}, {year}, quarter {quarter}."
        )

    if len(matching_packages) > 1:

        print(
            "Warning: several XLSX resources found. "
            "Using the most recently modified dataset."
        )

        matching_packages.sort(
            key=lambda item: (
                item[0].get("metadata_modified", ""),
                item[1].get("last_modified", "")
            ),
            reverse=True
        )

    return matching_packages[0]


def fetch_contracts(
    contract_type,
    year=2026,
    quarters=CONTRACT_QUARTERS
):
    """
    Download contract datasets and load
    all Excel worksheets into Pandas.
    """

    client = CKANClient()

    results = {}

    for quarter in quarters:

        print(
            f"\nSearching {contract_type}: "
            f"{year}, quarter {quarter}"
        )

        package, resource = find_contract_resource(
            client,
            contract_type,
            year,
            quarter
        )

        resource_id = resource.get("id")

        if resource_id:

            resource = client.get_resource(resource_id)

        resource_url = resource.get("url")

        if not resource_url:
            raise ValueError(
                f"No URL found for: {package.get('title')}"
            )

        file_name = (
            f"{contract_type}_{year}_q{quarter}.xlsx"
        )

        file_path = (
            CACHE_DIR /
            "contracts" /
            contract_type /
            file_name
        )

        print(f"Downloading: {package.get('title')}")

        client.download_url(
            resource_url,
            file_path
        )

        # Load all worksheets in the Excel file
        worksheets = pd.read_excel(
            file_path,
            sheet_name=None,
            dtype=str,
            keep_default_na=False,
            engine="openpyxl"
        )

        dataset_name = (
            f"{contract_type}_{year}_q{quarter}"
        )

        results[dataset_name] = {
            "title": package.get("title"),
            "file": file_path,
            "sheets": worksheets
        }

        for sheet_name, dataframe in worksheets.items():

            print(
                f"Sheet: {sheet_name} | "
                f"Records: {len(dataframe)}"
            )

    return results


if __name__ == "__main__":

    print("Starting contract data retrieval...")

    formalized = fetch_contracts("formalized")

    minor = fetch_contracts("minor")

    print("\nContract retrieval completed.")

    print(
        f"Formalized datasets: {len(formalized)}"
    )

    print(
        f"Minor contract datasets: {len(minor)}"
    )
