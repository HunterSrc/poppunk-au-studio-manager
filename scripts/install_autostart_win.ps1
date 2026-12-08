param(
    [switch]$Uninstall
)

$TaskName = "PopPunkAUStudioManager"
$ProjectDir = (Resolve-Path (Join-Path $PSScriptRoot "..")).Path
$PythonW = Join-Path $ProjectDir ".venv\Scripts\pythonw.exe"

if ($Uninstall) {
    if (Get-ScheduledTask -TaskName $TaskName -ErrorAction SilentlyContinue) {
        Unregister-ScheduledTask -TaskName $TaskName -Confirm:$false
        Write-Host "Attività pianificata '$TaskName' rimossa con successo." -ForegroundColor Green
    } else {
        Write-Host "Nessuna attività pianificata trovata con nome '$TaskName'." -ForegroundColor Yellow
    }
    exit 0
}

if (-not (Test-Path $PythonW)) {
    Write-Host "Ambiente virtuale non trovato. Esegui prima scripts\start.bat per inizializzare .venv." -ForegroundColor Red
    exit 1
}

$Action = New-ScheduledTaskAction `
    -Execute $PythonW `
    -Argument "-m uvicorn backend.main:app --host 127.0.0.1 --port 8765" `
    -WorkingDirectory $ProjectDir

$Trigger = New-ScheduledTaskTrigger -AtLogOn -User $env:USERNAME
$Settings = New-ScheduledTaskSettingsSet -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -StartWhenAvailable

Register-ScheduledTask `
    -TaskName $TaskName `
    -Action $Action `
    -Trigger $Trigger `
    -Settings $Settings `
    -Description "Avvia PopPunk AU Studio Manager in background all'accesso di Windows." `
    -Force | Out-Null

Write-Host "Autostart Windows configurato! Task '$TaskName' registrato (nessuna finestra console)." -ForegroundColor Green
