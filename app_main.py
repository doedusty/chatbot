from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from typing import List
from pydantic import BaseModel
from at_db import init_db, get_by_naics, query_multiple
from at_search import load_index, find_best_matches

class QueryRequest(BaseModel):
    input_type: str
    text: str
    top_n: int = 3

class QueryResponse(BaseModel):
    best_match: dict | None
    matches: list
    confidence: float
    query_text: str

app = FastAPI(title='Appetite Triage Assistant - Prototype')
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event('startup')
def startup_event():
    init_db()
    load_index()

@app.post('/api/query', response_model=QueryResponse)
def api_query(req: QueryRequest):
    text = req.text.strip()
    if not text:
        raise HTTPException(status_code=400, detail='text is required')
    input_type = req.input_type.lower()
    if input_type == 'naics':
        rec = get_by_naics(text)
        if rec:
            return QueryResponse(best_match=rec, matches=[rec], confidence=1.0, query_text=text)
    # other types fall back to TF-IDF
    matches = find_best_matches(text, top_n=req.top_n)
    codes = [m[0] for m in matches if m[0]]
    recs = query_multiple(codes)
    recs_sorted = []
    for code,score in matches:
        for r in recs:
            if r.get('naics_code') == code:
                recs_sorted.append((r, score))
                break
    records = [r for r,s in recs_sorted]
    confidence = recs_sorted[0][1] if recs_sorted else 0.0
    best = recs_sorted[0][0] if recs_sorted else None
    return QueryResponse(best_match=best, matches=records, confidence=confidence, query_text=text)
