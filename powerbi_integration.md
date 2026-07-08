Power BI integration (MVP)

1. Data source: Use the API REST endpoint exposed by the FastAPI app.
   - Endpoint: http://localhost:8000/api/query
   - Method: POST
   - Body: JSON {"input_type":"description","text":"your business description","top_n":3}

2. Power BI steps (Desktop):
   - Home -> Get Data -> Web -> Advanced -> Enter POST URL and Headers (Content-Type: application/json)
   - Put JSON body in the request. You can use Power Query to parameterize the text field.
   - Parse JSON response to table. Map fields:
       best_match.naics_code
       best_match.naics_title
       best_match.naics_description
       best_match.btu_segment
       best_match.appetite_category
       best_match.hazard_grade_gl
       best_match.hazard_grade_umbrella
       best_match.underwriting_notes

3. UX: Build a simple report with a text input parameter and a button to refresh the query.

4. Refresh: For interactive prototyping, use "Refresh" in Desktop after changing parameter. For scheduled refresh, publish the API to a reachable host and configure Gateway.
