[CmdletBinding()]
param(
    [string]$DriveFolder,
    [ValidatePattern('^[A-Za-z0-9_-]+$')][string]$DeviceLabel = 'Desktop'
)
$ErrorActionPreference = 'Stop'
$repo = (Resolve-Path -LiteralPath (Join-Path $PSScriptRoot '..')).Path
$python = Join-Path $repo '.venv\Scripts\python.exe'
if (-not (Test-Path -LiteralPath $python -PathType Leaf)) { throw 'Repository Python environment not found.' }
if (-not $DriveFolder) {
    $candidate = 'G:\My Drive\ForesightAI Research Sync'
    if (Test-Path -LiteralPath $candidate -PathType Container) { $DriveFolder = $candidate }
    else { $DriveFolder = Read-Host 'Enter the full path to your existing private Google Drive research folder' }
}
if (-not (Test-Path -LiteralPath $DriveFolder -PathType Container)) { throw 'Drive folder not found. Start Google Drive for desktop and verify its local path.' }
$base = (Resolve-Path -LiteralPath $DriveFolder).Path
$destination = Join-Path $base $DeviceLabel
Write-Host "Repository: $repo"
Write-Host "Destination: $destination"
Write-Host 'Mode: complete private result ZIPs and aggregate metrics; no checkpoints or model weights.'
Write-Host 'Only use authorized private storage. Confirm your dataset permissions.'
if ((Read-Host 'Authorize automatic full archive sync to this folder (type YES)') -cne 'YES') { throw 'Canceled.' }
New-Item -ItemType Directory -Path $destination -Force | Out-Null
$install = Join-Path $env:LOCALAPPDATA 'ForesightAIResearchSync'
New-Item -ItemType Directory -Path $install -Force | Out-Null
$script = Join-Path $install 'sync_results.py'
$config = Join-Path $install 'config.json'
Copy-Item -LiteralPath (Join-Path $PSScriptRoot 'sync_research_results.py') -Destination $script -Force
[ordered]@{repo=$repo;destination=$destination;full_archives=$true} | ConvertTo-Json | Set-Content -LiteralPath $config -Encoding UTF8
& $python $script --config $config
$initial = $LASTEXITCODE
$pythonw = Join-Path $repo '.venv\Scripts\pythonw.exe'
if (-not (Test-Path -LiteralPath $pythonw)) { $pythonw = $python }
$action = New-ScheduledTaskAction -Execute $pythonw -Argument ('"{0}" --config "{1}"' -f $script,$config) -WorkingDirectory $repo
$trigger = New-ScheduledTaskTrigger -Once -At (Get-Date).AddMinutes(1) -RepetitionInterval (New-TimeSpan -Minutes 5) -RepetitionDuration (New-TimeSpan -Days 3650)
$principal = New-ScheduledTaskPrincipal -UserId ([System.Security.Principal.WindowsIdentity]::GetCurrent().Name) -LogonType Interactive -RunLevel Limited
$settings = New-ScheduledTaskSettingsSet -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -StartWhenAvailable -MultipleInstances IgnoreNew -ExecutionTimeLimit (New-TimeSpan -Minutes 4)
Register-ScheduledTask -TaskName 'ForesightAI Research Sync' -Action $action -Trigger $trigger -Principal $principal -Settings $settings -Description 'Opt-in completed private research archive backup.' -Force | Out-Null
Write-Host "Sync installed. Log: $install\sync.log" -ForegroundColor Green
if ($initial -ne 0) { Write-Warning 'Initial sync reported skipped or failed archives; inspect log.' }
Write-Host 'Google Drive desktop handles cloud upload. Verify the files on drive.google.com.'
