# ===============================
# Base image
# ===============================
FROM python:3.11-slim

# ===============================
# Environment
# ===============================
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# ===============================
# Work directory
# ===============================
WORKDIR /app

# ===============================
# System deps (для tgcrypto)
# ===============================
RUN apt-get update && apt-get install -y \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# ===============================
# Install Python deps
# ===============================
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# ===============================
# Copy project
# ===============================
COPY . .

# ===============================
# Create runtime folders
# ===============================
RUN mkdir -p logs databases config

# ===============================
# Default command
# ===============================
CMD ["python", "main.py"]