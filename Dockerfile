FROM python:3.13-slim
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
WORKDIR /app
RUN apt-get update && apt-get install -y --no-install-recommends bash git ca-certificates \
    && rm -rf /var/lib/apt/lists/*
COPY requirements.lock.txt ./
RUN pip install --no-cache-dir -r requirements.lock.txt
RUN useradd --create-home app
COPY --chown=app:app . .
RUN mkdir -p /app/data /app/config && chown -R app:app /app
USER app
EXPOSE 9890
CMD ["python", "scripts/container_entrypoint.py"]
