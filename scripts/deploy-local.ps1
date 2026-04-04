param(
    [string]$ImageTag = "task-manager:local"
)

$ErrorActionPreference = "Stop"

Write-Host "Building image $ImageTag..."
docker build -t $ImageTag .

Write-Host "Stopping existing container if present..."
docker rm -f task-manager 2>$null | Out-Null

Write-Host "Starting new container..."
docker run -d `
    --name task-manager `
    -p 5000:5000 `
    -e APP_PORT=5000 `
    -e LOG_LEVEL=INFO `
    $ImageTag | Out-Null

Write-Host "Deployment complete. Health check:"
Write-Host "  Invoke-RestMethod http://127.0.0.1:5000/health"
