from typing import Optional

def format_id(document: dict) -> dict:
    """Convert MongoDB ObjectId to string in a document."""
    if document and "_id" in document:
        document["_id"] = str(document["_id"])
    return document
