from fastapi import FastAPI, UploadFile, File, Depends
from fastapi.responses import JSONResponse
from app.parser import parse_pdf_to_markdown
from app.extractor import extract_with_llm
from app.mapper import find_similar_mapping, apply_mapping
from app.schemas import ExtractedData
from app.database import get_db, ProcessedDocument
from sqlalchemy.orm import Session
import uuid

app = FastAPI(title="Datasheet Accelerator", version="0.1.0")

@app.post("/process", response_model=ExtractedData)
async def process_datasheet(
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    # Save temp file
    temp_path = f"/tmp/{file.filename}"
    with open(temp_path, "wb") as f:
        f.write(await file.read())

    # 1. Parse
    markdown = parse_pdf_to_markdown(temp_path)
    
    # 2. Extract with LLM
    extracted = extract_with_llm(markdown, file.filename)
    
    # 3. Try to reuse previous mapping
    similar = find_similar_mapping(extracted)
    if similar:
        extracted = apply_mapping(extracted, similar)
        extracted.confidence = 0.95

    # 4. Save to DB
    doc = ProcessedDocument(
        id=str(uuid.uuid4()),
        filename=file.filename,
        document_type=extracted.document_type,
        extracted_data=extracted.model_dump(),
        confidence=extracted.confidence
    )
    db.add(doc)
    db.commit()

    return extracted

@app.get("/health")
async def health():
    return {"status": "ok", "service": "datasheet-accelerator"}