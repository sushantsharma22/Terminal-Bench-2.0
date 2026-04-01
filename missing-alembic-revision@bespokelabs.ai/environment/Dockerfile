FROM python:3.12-slim-bookworm

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1

WORKDIR /app

COPY . /app/

RUN pip install --no-cache-dir -r /app/requirements.txt

# Create runtime dirs (db lives in /app/data/app.db)
RUN mkdir -p /app/data

CMD ["bash", "-lc", "python -m app.cli migrate && uvicorn app.main:app --host 0.0.0.0 --port 8000"]
