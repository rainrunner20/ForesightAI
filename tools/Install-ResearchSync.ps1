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
    $folderName = 'ForesightAI Research Sync'
    $roots = @()
    # Streaming Drive mounts can use any drive letter.
    foreach ($drive in (Get-PSDrive -PSProvider FileSystem)) {
        $roots += (Join-Path $drive.Root 'My Drive')
    }
    # Common mirrored Drive locations; do not search arbitrary personal files.
    foreach ($relative in @('Google Drive', 'Google Drive\My Drive', 'My Drive')) {
        $roots += (Join-Path $HOME $relative)
    }
    $found = @(
        foreach ($root in $roots) {
            $candidate = Join-Path $root $folderName
            if (Test-Path -LiteralPath $candidate -PathType Container -ErrorAction SilentlyContinue) {
                (Resolve-Path -LiteralPath $candidate).Path
            }
        }
    )
    $found = @($found | Sort-Object -Unique)
    if ($found.Count -eq 1) {
        $DriveFolder = $found[0]
        Write-Host "Auto-detected: $DriveFolder" -ForegroundColor Green
    } elseif ($found.Count -gt 1) {
        Write-Host 'Multiple research folders found. Select the correct private Google Drive account:'
        for ($i = 0; $i -lt $found.Count; $i++) {
            Write-Host ("{0}. {1}" -f ($i + 1), $found[$i])
        }
        $selection = Read-Host 'Enter folder number (or press Enter to cancel)'
        $number = 0
        if (-not [int]::TryParse($selection, [ref]$number) -or $number -lt 1 -or $number -gt $found.Count) {
            throw 'No valid folder selected. Setup canceled.'
        }
        $DriveFolder = $found[$number - 1]
    } else {
        Write-Host 'No existing research folder detected. Open Google Drive for desktop and sign into the correct account.'
        Write-Host 'In File Explorer, open My Drive and the existing ForesightAI Research Sync folder.'
        $DriveFolder = (Read-Host 'Paste the folder address from File Explorer, or press Enter to cancel').Trim().Trim('"')
        if (-not $DriveFolder) { throw 'Setup canceled; no folder selected.' }
    }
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
