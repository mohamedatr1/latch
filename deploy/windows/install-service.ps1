#Requires -Version 5.1
<#
.SYNOPSIS
  Installs Latch API + worker as Windows scheduled tasks (run at startup).
.DESCRIPTION
  Uses Task Scheduler instead of a native service because the console
  entry points are not Win32 services. Tasks run whether or not a user
  is signed in when using -RunLevel Highest from an elevated shell.
.PARAMETER DatabaseUrl
  PostgreSQL connection URL for the API and worker.
.PARAMETER Port
  API port (default 8000).
.EXAMPLE
  powershell -ExecutionPolicy Bypass -File deploy\windows\install-service.ps1 -DatabaseUrl "postgresql+psycopg://latch:pw@localhost:5432/latch"
#>
param(
  [Parameter(Mandatory = $true)][string]$DatabaseUrl,
  [int]$Port = 8000
)

$ErrorActionPreference = "Stop"
$Root = (Resolve-Path (Join-Path $PSScriptRoot "..\..")).Path
$ServerExe = Join-Path $Root ".venv\Scripts\latch-server.exe"
$WorkerExe = Join-Path $Root ".venv\Scripts\latch-worker.exe"

foreach ($exe in @($ServerExe, $WorkerExe)) {
  if (-not (Test-Path $exe)) {
    throw "Missing $exe - run: python -m venv .venv; .\.venv\Scripts\python -m pip install ."
  }
}

$envLine = "set DATABASE_URL=$DatabaseUrl&& set LATCH_PORT=$Port&& "
$apiCmd = "cmd.exe /c `"$envLine`"$ServerExe`""
$workerCmd = "cmd.exe /c `"$envLine`"$WorkerExe`""

schtasks.exe /Create /F /SC ONSTART /TN "LatchAPI" /TR $apiCmd /RL HIGHEST | Out-Null
schtasks.exe /Create /F /SC ONSTART /TN "LatchWorker" /TR $workerCmd /RL HIGHEST | Out-Null

schtasks.exe /Run /TN "LatchAPI" | Out-Null
schtasks.exe /Run /TN "LatchWorker" | Out-Null

Write-Host "Latch API and worker scheduled (LatchAPI, LatchWorker) and started."
Write-Host "Health check: http://localhost:$Port/health/ready"
Write-Host "Stop with: schtasks /End /TN LatchAPI; schtasks /End /TN LatchWorker"
