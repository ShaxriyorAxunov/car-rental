FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app ./app

# root bo'lmagan foydalanuvchi (xavfsizlik)
RUN useradd --create-home appuser
USER appuser

# PORT'ni server (masalan Render) beradi; lokal ishlaganda 5000
ENV PORT=5000
EXPOSE 5000
HEALTHCHECK CMD python -c "import os, urllib.request; urllib.request.urlopen(f'http://localhost:{os.environ[\"PORT\"]}/health')" || exit 1

CMD ["sh", "-c", "gunicorn --bind 0.0.0.0:${PORT} --workers 1 --threads 4 app.main:app"]
