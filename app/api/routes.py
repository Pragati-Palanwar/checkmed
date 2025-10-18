from fastapi import APIRouter, Depends, HTTPException, Query
from app.core.auth import verify_token
from app.models.schemas import AddNoteRequest

# Choose embedding function: prefer real_embedding, fall back to mock_embedding
try:
    from app.services.embedding import real_embedding as embed
except Exception:
    try:
        from app.services.embedding import mock_embedding as embed
    except Exception:
        raise ImportError("No embedding function found in app.services.embedding. Define real_embedding or mock_embedding.")

from app.services.store_inmemory import add_note, search

router = APIRouter()

@router.post("/add_note", dependencies=[Depends(verify_token)])
async def add_note_endpoint(payload: AddNoteRequest):
    if not payload.patient_id or not payload.note:
        raise HTTPException(status_code=400, detail="patient_id and note required")
    vec = embed(payload.note)
    add_note(payload.patient_id, payload.note, vec)
    return {"status": "ok"}

@router.get("/search_notes", dependencies=[Depends(verify_token)])
async def search_notes(q: str = Query(..., min_length=1)):
    qv = embed(q)
    results = search(qv, top_k=3)
    return {"query": q, "matches": results}
