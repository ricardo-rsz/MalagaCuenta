
import requests
from pathlib import Path
from urllib.parse import urlparse

from config.settings import (
    CKAN_API_URL,
    REQUEST_TIMEOUT
)


class CKANClient:
    """
    Client responsible for communicating
    with the Malaga Open Data CKAN API.
    """

    def __init__(self):

        # Create a reusable HTTP session
        self.session = requests.Session()

        self.session.headers.update({
            "User-Agent": "MalagaCuenta/1.0"
        })

    # ======================================
    # CKAN API REQUESTS
    # ======================================

    def _action(self, action, params=None):
        """
        Execute a CKAN API action and return its result.
        """

        # Build the complete URL for the requested CKAN action.
        url = f"{CKAN_API_URL}/{action}"

        # Send the request with the configured parameters and timeout.
        response = self.session.get(
            url,
            params=params or {},
            timeout=REQUEST_TIMEOUT
        )

        # Raise an exception when the server returns an HTTP error.
        response.raise_for_status()

        try:
            # Convert the response into data used by the rest of the project.
            data = response.json()

        except ValueError as error:
            raise RuntimeError(
                "The CKAN API did not return valid JSON."
            ) from error

        # Check the success field before returning the CKAN result.
        if not data.get("success"):
            raise RuntimeError(
                f"CKAN API error: {data.get('error')}"
            )

        return data["result"]

    def get_resource(self, resource_id):
        """
        Retrieve information about a resource
        using its resource ID.
        """

        # Request metadata associated with the resource identifier.
        return self._action(
            "resource_show",
            {"id": resource_id}
        )

    def search_packages(self, query, rows=100):
        """
        Search datasets in the CKAN catalogue.
        """

        # Run the package search and limit the number of returned records.
        result = self._action(
            "package_search",
            {
                "q": query,
                "rows": rows
            }
        )

        return result.get("results", [])

    def download_url(self, url, destination):
        """
        Download a file from a direct URL
        and save it locally.
        """

        # Allow downloads only from HTTP or HTTPS addresses.
        parsed_url = urlparse(url)

        if parsed_url.scheme not in ("http", "https"):
            raise ValueError("Invalid resource URL.")

        destination = Path(destination)

        # Create the destination directory when it does not exist.
        destination.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        with self.session.get(
            url,
            timeout=REQUEST_TIMEOUT,
            stream=True
        ) as response:

            # Stop the download when the HTTP response is unsuccessful.
            response.raise_for_status()

            with destination.open("wb") as file:

                # Download the file in chunks to avoid loading it fully into memory.
                for chunk in response.iter_content(
                    chunk_size=65536
                ):
                    if chunk:
                        file.write(chunk)

        # Reject downloads that are empty or have not created a file.
        if not destination.exists() or destination.stat().st_size == 0:
            raise RuntimeError(
                f"Downloaded file is empty: {destination}"
            )

        return destination

    def download_resource(self, resource_id, destination):
        """
        Retrieve resource metadata and download
        the file using its official URL.
        """

        # Fetch metadata first to obtain the resource's official URL.
        resource = self.get_resource(resource_id)

        resource_url = resource.get("url")

        if not resource_url:
            raise ValueError(
                f"No download URL found for {resource_id}"
            )

        # Download the file while preserving the metadata returned by CKAN.
        file_path = self.download_url(
            resource_url,
            destination
        )

        return file_path, resource
