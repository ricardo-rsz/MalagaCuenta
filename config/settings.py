from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]

CACHE_DIR = BASE_DIR / "data" / "cache"

PORTAL_URL = "https://datosabiertos.malaga.eu/"

CKAN_API_URL = f"{PORTAL_URL}/es/api/3/action"

RESOURCE_SHOW_URL = f"{CKAN_API_URL}/resource_show"
PACKAGE_SEARCH_URL = f"{CKAN_API_URL}/package_search"

DATASTORE_SEARCH_URL = f"{CKAN_API_URL}/datastore_search"

REQUEST_TIMEOUT = 30
RECORDS_PER_REQUEST = 1000

BUDGET_RESOURCES = {

    # Main budgets
    "budget_2025": "fbddc0ab-9cf7-4b1d-9a44-da8bc90e7a5d",
    "budget_2026": "ee6b3124-3429-488e-b923-74bee6d821c2",

    # Municipal entities
    "entities_2025": "58aeceeb-9a04-44c5-ae8d-4cd6af12cf0e",
    "entities_2026": "81ba7aa6-e2ef-4678-a607-0bbbbbc2f3de",

    # Organic classification
    "organic_2025": "7733b5b5-bb68-46c3-bb5e-4c2f6d37e896",
    "organic_2026": "7c6ed1c7-8302-42f8-accd-00c0a4978e0a",

    # Expenditure programs
    "programs_2025": "768b75c6-0258-4c27-9687-590e258e6c4c",
    "programs_2026": "295617b5-60e2-4348-8e52-eef7a27995a8",

    # Economic classification
    "economic_2025": "bf615d4d-9958-4abf-b07a-6dc3fcfc604b",
    "economic_2026": "4573cc0e-aebe-4c7b-9d77-aef52588a168",

    # Consolidated budget
    "consolidated_2026": "d50a576f-00c8-4593-857b-be5f8e534b93"
}

CONTRACT_QUARTERS = (1, 2, 3)

CONTRACT_SEARCH_TERMS = {
    "formalized": "Contratos Formalizados",
    "minor": "Contratos Menores"
}
