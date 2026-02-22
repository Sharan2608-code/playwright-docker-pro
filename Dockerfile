FROM mcr.microsoft.com/playwright/python:v1.58.0-jammy

WORKDIR /app

# Install system dependencies for SQLite
RUN apt-get update && apt-get install -y sqlite3

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Run the E2E test with detailed output
CMD ["pytest", "-s", "tests/test_courier_e2e.py"]