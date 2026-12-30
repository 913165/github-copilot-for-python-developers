FROM python:3.15-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY lunch ./lunch

RUN useradd --create-home app && chown -R app:app /app
USER app

EXPOSE 8000

CMD ["fastapi", "run", "lunch/main.py", "--host", "0.0.0.0", "--port", "8000"]
