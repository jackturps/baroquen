# Installs baroquen's dependencies (python and pandoc) with winget.
# Run from powershell: powershell -ExecutionPolicy Bypass -File deps\windows.ps1

function Test-Installed($command) {
    # "python" can be the microsoft store stub, which exists but doesn't run
    try { & $command --version *> $null; return $LASTEXITCODE -eq 0 } catch { return $false }
}

if (Test-Installed "python") {
    Write-Host "python already installed"
} else {
    winget install --id Python.Python.3.14 -e --accept-source-agreements --accept-package-agreements
}

if (Test-Installed "pandoc") {
    Write-Host "pandoc already installed"
} else {
    winget install --id JohnMacFarlane.Pandoc -e --accept-source-agreements --accept-package-agreements
}

Write-Host "done. open a new terminal so the updated PATH is picked up."
