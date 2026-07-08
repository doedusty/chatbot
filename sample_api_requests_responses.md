Sample requests/responses

1) Query by NAICS code
Request:
POST /api/query
{ "input_type": "naics", "text": "722511" }

Response:
{
  "best_match": {"naics_code":"722511","naics_title":"Full-Service Restaurants","naics_description":"...","btu_segment":"Hospitality","appetite_category":"Preferred","hazard_grade_gl":"3","hazard_grade_umbrella":"3","underwriting_notes":"Kitchen exposures..."},
  "matches": [...],
  "confidence": 1.0,
  "query_text": "722511"
}

2) Query by description
Request:
{ "input_type": "description", "text": "Fast casual pizza with dine-in and delivery" }

Response: best matching NAICS record plus top 3 matches with confidence scores.
