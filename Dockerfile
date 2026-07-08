FROM python:3.11-slim
WORKDIR /app
ENV PYTHONUNBUFFERED=1
# Use the generated requirements file
COPY appetite-triage_requirements.txt ./requirements.txt
RUN pip install --no-cache-dir -r requirements.txt
# Copy app files (root-level prototype layout)
COPY at_db.py at_search.py loader_at.py app_main.py ./
EXPOSE 8000
CMD ["uvicorn","app_main:app","--host","0.0.0.0","--port","8000"]
