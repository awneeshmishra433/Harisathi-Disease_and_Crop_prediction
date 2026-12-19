FROM python:3.13-slim

# Prevent Python bytecode files and enable unbuffered logs
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1 \
    PORT=8080

# Run as a non-root user for security
RUN useradd -m -u 1000 appuser
ENV HOME=/home/appuser \
    PATH="/home/appuser/.local/bin:${PATH}"

WORKDIR /app

# Install minimal production dependencies (CPU-only PyTorch wheels)
COPY --chown=appuser:appuser app/requirements.txt ./requirements.txt
RUN pip install --upgrade pip \
    && pip install -r requirements.txt

# Copy only the production Flask application (excludes notebooks, raw data, duplicate models)
COPY --chown=appuser:appuser app/ ./

USER appuser

EXPOSE 8080

HEALTHCHECK --interval=30s --timeout=10s --start-period=60s --retries=3 \
    CMD python -c "import os, urllib.request; port = os.environ.get('PORT', '8080'); urllib.request.urlopen(f'http://127.0.0.1:{port}/health', timeout=5)" || exit 1

CMD ["sh", "-c", "exec gunicorn --workers 1 --threads 2 --timeout 120 --bind 0.0.0.0:${PORT:-8080} --log-level info app:app"]
