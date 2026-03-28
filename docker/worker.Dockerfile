FROM python:3.12-slim

WORKDIR /code

COPY pyproject.toml .
RUN pip install --no-cache-dir celery redis sqlalchemy psycopg[binary]

COPY . .

CMD ["python", "-m", "app.workers.celery_app"]
