#!/usr/bin/env bash
set -euo pipefail

IMAGE_TAG="${1:-task-manager:local}"

echo "Building image ${IMAGE_TAG}..."
docker build -t "${IMAGE_TAG}" .

echo "Stopping existing container if present..."
docker rm -f task-manager >/dev/null 2>&1 || true

echo "Starting new container..."
docker run -d \
  --name task-manager \
  -p 5000:5000 \
  -e APP_PORT=5000 \
  -e LOG_LEVEL=INFO \
  "${IMAGE_TAG}" >/dev/null

echo "Deployment complete. Health check:"
echo "  curl http://127.0.0.1:5000/health"
