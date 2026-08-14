$services = [ordered]@{
    "Auth"       = @{ Path = "services\auth";        Port = 8001 }
    "Gateway"    = @{ Path = "services\llm-gateway"; Port = 8002 }
    "Ingestion"  = @{ Path = "services\ingestion";   Port = 8003 }
    "Retrieval"  = @{ Path = "services\retrieval";   Port = 8004 }
    "Agent"      = @{ Path = "services\agent";       Port = 8005 }
}

foreach ($svc in $services.Keys) {
    $info = $services[$svc]
    $cmd = "cd `"$PWD\$($info.Path)`"; python -m uvicorn app.main:app --port $($info.Port) --reload"
    Start-Process powershell -ArgumentList "-NoExit", "-Command", $cmd
    Start-Sleep -Milliseconds 800
}

$frontendPort = 3000
$frontendCmd = "cd `"$PWD\frontend`"; python -m http.server $frontendPort --bind 127.0.0.1"
Start-Process powershell -ArgumentList "-NoExit", "-Command", $frontendCmd
Start-Sleep -Milliseconds 800

$frontendUrl = "http://127.0.0.1:$frontendPort"
Start-Process $frontendUrl

Write-Host "`nAll 5 services and frontend are launching in separate windows." -ForegroundColor Green
Write-Host "Frontend -> $frontendUrl" -ForegroundColor Cyan
Write-Host "Open Swagger UI once they're up:" -ForegroundColor Yellow
Write-Host "  Auth      -> http://127.0.0.1:8001/docs"
Write-Host "  Gateway   -> http://127.0.0.1:8002/docs"
Write-Host "  Ingestion -> http://127.0.0.1:8003/docs"
Write-Host "  Retrieval -> http://127.0.0.1:8004/docs"
Write-Host "  Agent     -> http://127.0.0.1:8005/docs"
