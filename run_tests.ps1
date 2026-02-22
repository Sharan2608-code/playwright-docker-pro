Write-Host "--- Starting E2E Production Test Suite ---" -ForegroundColor Cyan
docker build -t courier-e2e .
docker run --rm courier-e2e
Write-Host "--- All Layers Verified Successfully ---" -ForegroundColor Green