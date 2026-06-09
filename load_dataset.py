import os
import requests

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FUSEKI_DATA_URL = "http://localhost:3030/recipes/data"
TTL_FILE = os.path.join(BASE_DIR, "recipes_partial.ttl")

FUSEKI_USER = os.getenv("FUSEKI_USER", "admin")
FUSEKI_PASSWORD = os.getenv("FUSEKI_PASSWORD", "admin")


def main():
    delete_url = f"{FUSEKI_DATA_URL}?default"
    response = requests.delete(delete_url, auth=(FUSEKI_USER, FUSEKI_PASSWORD))
    response.raise_for_status()

    with open(TTL_FILE, "rb") as f:
        response = requests.post(
            delete_url,
            data=f,
            headers={"Content-Type": "text/turtle"},
            auth=(FUSEKI_USER, FUSEKI_PASSWORD)
        )

    response.raise_for_status()
    print("Dataset loaded successfully.")


if __name__ == "__main__":
    main()