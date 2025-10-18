from dataclasses import dataclass
import numpy as np
from typing import List

@dataclass
class NoteRecord:
    patient_id: str
    note: str
    vector: np.ndarray

_store: List[NoteRecord] = []

def add_note(patient_id: str, note: str, vector: np.ndarray):
    _store.append(NoteRecord(patient_id=patient_id, note=note, vector=vector))

def search(query_vec: np.ndarray, top_k: int = 3):
    if not _store:
        return []
    mat = np.vstack([r.vector for r in _store])
    sims = mat @ query_vec
    idxs = sims.argsort()[::-1][:top_k]
    results = []
    for i in idxs:
        r = _store[i]
        results.append({
            "patient_id": r.patient_id,
            "note": r.note,
            "score": round(float(sims[i]), 2)
        })
    return results

