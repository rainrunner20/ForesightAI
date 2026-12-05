$ErrorActionPreference = "Stop"
$configPath = Join-Path $env:LOCALAPPDATA "ForesightAIResearchSync\config.json"
if (!(Test-Path -LiteralPath $configPath)) { throw "Research sync config not found. Download the Studio Papers folder to local_research\papers manually." }
$config = Get-Content -LiteralPath $configPath -Raw | ConvertFrom-Json
$folder = Join-Path (Split-Path $config.destination -Parent) "Studio Papers"
if (!(Test-Path -LiteralPath $folder)) { $folder = Join-Path $config.destination "Studio Papers" }
if (!(Test-Path -LiteralPath $folder)) { throw "Studio Papers is not available in Drive Desktop yet. Open Drive and sync/download it." }
$target = Join-Path $PSScriptRoot "local_research\papers"
New-Item -ItemType Directory -Path $target -Force | Out-Null
$files = @(Get-ChildItem -LiteralPath $folder -File -Filter "*.pdf")
if ($files.Count -eq 0) { throw "No synced PDF files found." }
foreach ($file in $files) {
    $dst = Join-Path $target $file.Name
    if (Test-Path -LiteralPath $dst) {
        if ((Get-FileHash -LiteralPath $file.FullName).Hash -ne (Get-FileHash -LiteralPath $dst).Hash) { Write-Warning "Different local file retained: $($file.Name)" }
    } else { Copy-Item -LiteralPath $file.FullName -Destination $dst }
}
Write-Host "Local PDF corpus: $(@(Get-ChildItem -LiteralPath $target -File -Filter '*.pdf').Count) files at $target"
