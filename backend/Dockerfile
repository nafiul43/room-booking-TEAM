FROM python:3.12-slim

WORKDIR /app

COPY pyproject.toml ./
COPY roombooker ./roombooker
RUN pip install --no-cache-dir .

# The SQLite file lives in /data, which Compose keeps in a named volume.
RUN useradd --system --no-create-home app \
    && mkdir /data \
    && chown app /data
ENV DATABASE_URL=sqlite:////data/roombooker.db

USER app
EXPOSE 8000
CMD ["uvicorn", "roombooker.api:app", "--host", "0.0.0.0", "--port", "8000"]
