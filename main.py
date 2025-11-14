import os
import requests
from dotenv import load_dotenv # change your variables here
from project_poster import poster


load_dotenv()

from tag_reader import fetch_tags
from slugify import slugify

def main() -> None:
    tags = fetch_tags()

    # mapping : name -> slug
    mapping = {tag["name"]: slugify(tag["name"]) for tag in tags}
    # print(mapping)
    
    # Create projects
    for name, slug in mapping.items():
        poster(name, slug)

if __name__ == "__main__":
    main()
