from schemas import ExtractedData
from typing import Dict

# Simple in-memory mapping store (replace with DB later)
MAPPINGS: Dict[str, Dict] = {}

def find_similar_mapping(extracted: ExtractedData) -> Dict | None:
    """Very basic similarity - improve with embeddings later"""
    # Placeholder: match by document_type + tag_number pattern
    key = f"{extracted.document_type}_{extracted.tag_number}"
    return MAPPINGS.get(key)

def apply_mapping(extracted: ExtractedData, mapping: Dict) -> ExtractedData:
    """Apply saved field mappings"""
    # TODO: Add real transformation logic
    return extracted

def save_mapping(tag_pattern: str, mapping: Dict):
    MAPPINGS[tag_pattern] = mapping