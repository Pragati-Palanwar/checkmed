from pydantic import BaseModel

class AddNoteRequest(BaseModel):
    patient_id: str
    note: str

class Match(BaseModel):
    patient_id: str
    note: str
    score: float
