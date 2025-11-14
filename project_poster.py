import os
from typing import Dict, Any

import requests
from dotenv import load_dotenv

# Charger les variables d'environnement depuis .env
load_dotenv()


def poster(name: str, slug: str) -> Dict[str, Any]:
    """ 
    send a POST request to create a new project
    Args:
        name: The name of the project
        slug: The slug of the project
    Returns:
        The JSON response from the API
    Raises:
        ValueError: If the X-ESCAPE-API-KEY is not defined in .env
        Exception: If the request fails
    """

    api_key = os.getenv("X-ESCAPE-API-KEY")
    if not api_key:
        raise ValueError("Le token X-ESCAPE-API-KEY is not defined in .env")
    
    url = "https://public.escape.tech/v3/projects"
    headers = {
        "Content-Type": "application/json",
        "X-ESCAPE-API-KEY": api_key
    }
    data = {
        "name": name,
        "slug": slug,
        "bindings": []
    }
    
    response = requests.post(url, headers=headers, json=data)
    if response.status_code != 200 and response.status_code != 201:
        raise Exception(f"Erreur API : {response.status_code} - {response.text}")
    
    return response.json()

