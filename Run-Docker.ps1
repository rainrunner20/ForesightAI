[CmdletBinding()]
param([ValidateSet('Replay','Gpu','Stop','Status','Logs')][string]$Mode='Replay')
$ErrorActionPreference='Stop'
Set-Location $PSScriptRoot
function Invoke-Docker([string[]]$Arguments) {
    & docker @Arguments
    if ($LASTEXITCODE -ne 0) { throw "Docker command failed (exit $LASTEXITCODE)." }
}
if (!(Get-Command docker -ErrorAction SilentlyContinue)) { throw 'Install Docker Desktop and enable the WSL 2 backend first.' }
Invoke-Docker @('info','--format','{{.ServerVersion}}')
switch ($Mode) {
    'Stop' { Invoke-Docker @('compose','--profile','gpu','down'); return }
    'Status' { Invoke-Docker @('compose','--profile','gpu','ps','-a'); return }
    'Logs' { Invoke-Docker @('compose','--profile','gpu','logs','--tail','100'); return }
}
# Stop only this project's containers; never remove volumes or host files.
Invoke-Docker @('compose','--profile','gpu','down')
if ($Mode -eq 'Gpu') {
    New-Item -ItemType Directory -Force -Path 'local_research/papers','outputs' | Out-Null
    Invoke-Docker @('compose','--profile','gpu','build','gpu')
    Invoke-Docker @('compose','--profile','gpu','run','--rm','--no-deps','gpu','python','-m','demo_lab.container_entry','preflight')
    Invoke-Docker @('compose','--profile','gpu','up','-d','--wait','gpu')
} else {
    Invoke-Docker @('compose','up','-d','--build','--wait','replay')
}
Write-Host 'Open http://127.0.0.1:8765'
Start-Process 'http://127.0.0.1:8765'
