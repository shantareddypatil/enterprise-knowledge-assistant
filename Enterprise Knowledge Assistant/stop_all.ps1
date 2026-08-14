# Stop all Enterprise Knowledge Assistant services.
Get-Process python* -ErrorAction SilentlyContinue | Stop-Process -Force
Write-Host "All services stopped." -ForegroundColor Green
