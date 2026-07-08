Windows deployment (MVP)

Prereqs:
- Windows 11
- Docker Desktop installed and running
- Power BI Desktop installed
- (Optional) Ollama installed for LLM usage (see below)

Quick start:
1. Place the two Excel attachments into ./data (create './data' folder at repo root) with names:
   - BTU NAICS Appetite Guide.xlsx
   - BTU NAICS GL+Umbrella Hazard Grade Index.xlsx
2. Build and run the API container:
   - docker compose -f appetite-triage_docker-compose.yml up --build -d
3. Run the loader locally to populate DB and index (recommended first run):
   - python loader_at.py --appetite "./data/BTU NAICS Appetite Guide.xlsx" --hazard "./data/BTU NAICS GL+Umbrella Hazard Grade Index.xlsx"
4. Test:
   - curl -X POST http://localhost:8000/api/query -H "Content-Type: application/json" -d '{"input_type":"description","text":"coffee shop"}'

Optional: Ollama + Llama 3
- Install Ollama: https://ollama.com/docs
- Pull model: ollama pull meta-llama/Llama-3-8b
- For RAG generation, call Ollama local API with retrieved record text as context.
