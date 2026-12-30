FROM python:3.15-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt \
    && useradd --create-home --uid 10001 app

COPY --chown=app:app shed ./shed
COPY --chown=app:app make_admin.py ./

USER app
EXPOSE 8000

CMD ["fastapi", "run", "shed/main.py", "--host", "0.0.0.0", "--port", "8000"]
