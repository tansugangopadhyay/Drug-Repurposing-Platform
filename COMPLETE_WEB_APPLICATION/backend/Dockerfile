# Use pre-built PyTorch ML image for faster builds and ML support
FROM pytorch/pytorch:2.0.1-cuda11.7-cudnn8-runtime AS builder

WORKDIR /app

# Copy requirements and install only missing Python dependencies
COPY requirements.txt .
RUN pip install --default-timeout=100 --no-cache-dir -i https://pypi.org/simple -r requirements.txt

# Copy application code
COPY . .

# Create non-root user for security
RUN useradd --create-home --shell /bin/bash app \
    && chown -R app:app /app
USER app

# Health check
HEALTHCHECK --interval=30s --timeout=30s --start-period=5s --retries=3 \
    CMD curl -f http://localhost:5000/api/health || exit 1

EXPOSE 5000

CMD ["python", "run.py"]

