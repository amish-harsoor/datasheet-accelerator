import json
import ollama
from app.schemas import ExtractedData, DocumentType
from app.config import settings

SYSTEM_PROMPT = """You are an expert engineering document parser.
Extract structured data from the datasheet markdown.
Return ONLY valid JSON matching the provided schema. Be precise with numbers."""

def extract_with_llm(markdown: str, filename: str) -> ExtractedData:
    prompt = f"""{SYSTEM_PROMPT}

Filename: {filename}
Document content:
{markdown[:15000]}

Return valid JSON for ExtractedData schema."""

    try:
        response = ollama.chat(
            model=settings.OLLAMA_MODEL,
            messages=[{"role": "user", "content": prompt}],
            format="json"
        )
        data = json.loads(response['message']['content'])
        data["filename"] = filename
        return ExtractedData(**data)
    except Exception as e:
        print(f"LLM extraction error: {e}")
        return ExtractedData(filename=filename, document_type=DocumentType.UNKNOWN)