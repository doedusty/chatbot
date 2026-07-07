Recommended local LLM (Ollama + Llama 3)

- Install Ollama (Windows): https://ollama.com/docs/installation
- Pull a Llama-3 model: ollama pull meta-llama/Llama-3-8b
- Run model (Ollama manages the local process). Use Ollama HTTP API (default :11434) or CLI to query.

Integration pattern:
1. Use our API to retrieve top-N matching NAICS records.
2. Construct a prompt attaching the retrieved record(s) as context and forward user question to Ollama for a natural-language explanation.
3. Return the LLM answer plus structured fields.

Security: Run Ollama on protected internal host; do not expose publicly without auth.
