from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any, Literal
from enum import Enum

class DocumentType(str, Enum):
    INSTRUMENT_DATASHEET = "instrument_datasheet"      # BEC-1 style
    PERFORMANCE_TABLE = "performance_table"            # GE-1 style
    SIZING_CALCULATION = "sizing_calculation"          # SE-1 style
    UNKNOWN = "unknown"

class ExtractedData(BaseModel):
    document_type: DocumentType = DocumentType.UNKNOWN
    filename: str
    tag_number: Optional[str] = None
    job_no: Optional[str] = None
    project_name: Optional[str] = None
    fluid: Optional[str] = None
    
    # Common engineering fields
    body_material: Optional[str] = None
    cv: Optional[float] = None
    design_pressure: Optional[float] = None
    design_temperature: Optional[float] = None
    
    # For performance tables (GE-1 style)
    cases: Optional[List[Dict[str, Any]]] = None
    
    # Raw extracted data for debugging
    raw_data: Optional[Dict[str, Any]] = None
    confidence: float = Field(default=0.8, ge=0, le=1)

class MappingRule(BaseModel):
    source_field: str
    target_field: str
    transformation: Optional[str] = None