import os
from typing import List

import requests


def fetch_tags() -> List[str]:
    api_key = os.getenv("X-ESCAPE-API-KEY")
    if not api_key:
        raise ValueError("the X-ESCAPE-API-KEY is not defined in .env")

    url = "https://public.escape.tech/v3/tags"
    response = requests.get(url, headers={"X-ESCAPE-API-KEY": api_key})
    if response.status_code != 200:
        raise Exception(f"Erreur API : {response.status_code} - {response.text}")

    data = response.json()
    if isinstance(data, list):
        return data
    raise TypeError("Unexpected API response: the payload is not a list")

# TEST : def write_tags_to_file(tags: List[str], path: str = "tags.txt") -> None:
    """Write tags to a file
    Args:
        tags: The list of tags
        path: The path to the file
    Returns:
        None
    """
    with open(path, "w") as f:
        for tag in tags:
            f.write(f"{tag}\n")
