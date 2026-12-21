from io import BytesIO
import pandas as pd
from config.settings import BUDGET_RESOURCES, CACHE_DIR
from data.api.ckan_client import CKANClient

def read_csv_file(file_path):
    """Read a CSV file while preserving its original values as strings."""
    encodings = ("utf-8-sig", "cp1252", "latin-1")
    errors = []

    # Try common Spanish CSV encodings until the file parses successfully.
    for encoding in encodings:
        try:
            with open(file_path, "rb") as file:
                content = file.read()

            dataframe = pd.read_csv(
                BytesIO(content),
                sep=None,
                engine="python",
                dtype=str,
                keep_default_na=False,
                encoding=encoding
            )

            # Remove accidental whitespace from column names.
            dataframe.columns = [
                str(column).strip()
                for column in dataframe.columns
            ]

            return dataframe

        except (
            UnicodeDecodeError,
            pd.errors.ParserError,
            pd.errors.EmptyDataError
        ) as error:
            errors.append(str(error))

    raise ValueError(
        f"Unable to read CSV file: {file_path}. "
        f"Errors: {errors}"
    )


def fetch_budgets(resource_names=None):
    """Download municipal budget datasets and return Pandas DataFrames."""
    client = CKANClient()

    if resource_names is None:
        resource_names = list(BUDGET_RESOURCES.keys())

    datasets = {}

    # Download and convert each selected budget resource.
    for name in resource_names:
        resource_id = BUDGET_RESOURCES.get(name)
        if resource_id is None:
            raise ValueError(f"Unknown budget resource: {name}")

        print(f"Downloading: {name}")
        file_path = CACHE_DIR / "budgets" / f"{name}.csv"
        downloaded_file, _ = client.download_resource(
            resource_id,
            file_path
        )

        dataframe = read_csv_file(downloaded_file)
        datasets[name] = dataframe

        print(f"Downloaded {name}: {len(dataframe)} records")
        print(f"Columns: {list(dataframe.columns)}")

    return datasets


if __name__ == "__main__":
    print("Starting budget data retrieval...")
    budgets = fetch_budgets()
    print("\nBudget retrieval completed.")

    # Show a short preview of every downloaded budget dataset.
    for name, dataframe in budgets.items():
        print(f"\n{name}")
        print(dataframe.head())
