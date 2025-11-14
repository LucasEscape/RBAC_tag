# RBAC-TAG

The goal of this project is to automate the creation of projects based on tags from the Escape API.

## Overview

This Python script extracts all tags from the Escape API and automatically creates a new project for each tag using the tag's name and a generated slug.

## How It Works

1. **Fetch Tags** (`tag_reader.py`): Retrieves all available tags from the Escape API endpoint (`https://public.escape.tech/v3/tags`)

2. **Generate Slugs** (`slugify.py`): Converts tag names into URL-friendly slugs (e.g., "My super project" → "my-super-project")

3. **Create Projects** (`project_poster.py`): Sends POST requests to create new projects using the tag name and generated slug

4. **Main Script** (`main.py`): Orchestrates the entire process by combining all the above steps

## Prerequisites

- Python 3.x
- Required Python packages:
  - `requests`
  - `python-dotenv`

## Installation

1. Clone or download this repository

2. Install dependencies:
```bash
pip install requests python-dotenv
```

3. Create a `.env` file in the project root with your Escape API key:
```
X-ESCAPE-API-KEY=your_secret_token_here
```

## Usage

Run the main script:
```bash
python main.py
```

This will:
1. Fetch all tags from the Escape API
2. Generate a slug for each tag name
3. Create a new project for each tag with:
   - `name`: The original tag name
   - `slug`: The generated slug version
   - `bindings`: Empty array

## Project Structure

- `main.py` - Main entry point that orchestrates the workflow
- `tag_reader.py` - Fetches tags from the Escape API
- `slugify.py` - Converts strings to URL-friendly slugs
- `project_poster.py` - Creates new projects via POST request
- `.env` - Environment variables (not tracked in git, create your own)

## API Endpoints Used

- **GET** `https://public.escape.tech/v3/tags` - Retrieve all tags
- **POST** `https://public.escape.tech/v3/projects` - Create new projects

Both endpoints require the `X-ESCAPE-API-KEY` header for authentication.

## Error Handling

The script includes error handling for:
- Missing API key in `.env` file
- API request failures
- Unexpected API response formats

## Notes

- Each tag will result in one project creation
- Project names will match the original tag names
- Project slugs are automatically generated from tag names
- All projects are created with empty `bindings` arrays
