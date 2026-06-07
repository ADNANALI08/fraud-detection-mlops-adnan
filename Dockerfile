FROM python:3.11-slim

WORKDIR /app

# Install system utilities if needed, copy dependencies first to leverage build cache
COPY requirements.txt .

RUN pip install --upgrade pip

RUN pip install --no-cache-dir -r requirements.txt

# Copy source code and trained artifacts
COPY src/ ./src/
COPY models/ ./models/

EXPOSE 8000

# Start Uvicorn ASGI Server binding to port 8000
CMD ["uvicorn", "src.app:app", "--host", "0.0.0.0", "--port", "8000"]