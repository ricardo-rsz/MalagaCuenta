# MalagaCuenta

Desktop application for consulting, analyzing, and visualizing public data from the
Malaga City Council. The project retrieves budget and contract information from the
open data portal through CKAN.

## Requirements

- Python 3.10 or later
- Dependencies listed in `requirements.txt`

Install the dependencies with:

```bash
pip install -r requirements.txt
```

## Execution

Start the application from the project root:

```bash
python main.py
```

To download and inspect contract datasets directly:

```bash
python -m data.api.fetch_contracts
```

Downloaded files are cached under `data/cache/contracts/`. Contract data is loaded
with Pandas as text so identifiers and codes are not changed during conversion.

## Tests

Run the available test suite with:

```bash
pytest
```

## Structure

- `main.py`: application entry point.
- `config/`: URLs, resources, and shared configuration parameters.
- `data/api/`: CKAN connection and municipal data downloads.
- `data/cache/`: temporary storage for downloaded data.
- `data/processing/`: data cleaning and analysis.
- `interface/`: graphical interface, menus, and visual components.
- `charts/`: chart generation.
- `utilities/`: shared formatting and validation functions.
- `tests/`: automated tests.