"""
Helper utility functions.
"""

import json
from typing import Dict, Any, List


def load_json(file_path: str) -> Dict[str, Any]:
    """Load JSON file."""
    with open(file_path, 'r') as f:
        return json.load(f)


def save_json(data: Dict[str, Any], file_path: str) -> None:
    """Save data to JSON file."""
    with open(file_path, 'w') as f:
        json.dump(data, f, indent=2)


def load_csv(file_path: str) -> List[Dict[str, Any]]:
    """Load CSV file as list of dictionaries."""
    import csv
    with open(file_path, 'r') as f:
        reader = csv.DictReader(f)
        return list(reader)


def sanitize_input(text: str) -> str:
    """Sanitize user input."""
    return text.strip().replace('\n', ' ')
