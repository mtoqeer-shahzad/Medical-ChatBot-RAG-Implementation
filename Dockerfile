FROM python:3.10-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir --timeout=120 \
    torch --index-url https://download.pytorch.org/whl/cpu && \
    pip install --no-cache-dir --timeout=120 -r requirements.txt

COPY . .

EXPOSE 8000

CMD ["python", "-m", "app.application"]