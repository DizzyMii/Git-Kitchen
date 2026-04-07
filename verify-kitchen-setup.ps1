param(
    [switch]$Verbose
)

Write-Host "🧑‍🍳 Health Inspector: Checking your Git Kitchen workstations..." -ForegroundColor Cyan
Write-Host "--------------------------------------------------------"

$kitchenReady = $true

# 1. Check for Git
Write-Host "Checking for Git (The management system)... " -NoNewline
try {
    $gitVersion = git --version 2>$null
    if ($LASTEXITCODE -eq 0) {
        Write-Host "FOUND! ($gitVersion)" -ForegroundColor Green
    } else {
        Write-Host "MISSING!" -ForegroundColor Red
        Write-Host "  -> Please download and install Git from: https://git-scm.com/downloads" -ForegroundColor Yellow
        $kitchenReady = $false
    }
} catch {
    Write-Host "MISSING!" -ForegroundColor Red
    Write-Host "  -> Please download and install Git from: https://git-scm.com/downloads" -ForegroundColor Yellow
    $kitchenReady = $false
}

# 2. Check for an Editor (VS Code primarily, but just an advisory check)
Write-Host "Checking for VS Code (Your cutting board)... " -NoNewline
try {
    $codeVersion = code --version 2>$null
    if ($LASTEXITCODE -eq 0) {
        Write-Host "FOUND!" -ForegroundColor Green
    } else {
        Write-Host "MISSING or Not in Path!" -ForegroundColor Yellow
        Write-Host "  -> (Optional) We highly recommend VS Code: https://code.visualstudio.com/" -ForegroundColor DarkGray
    }
} catch {
    Write-Host "MISSING or Not in Path!" -ForegroundColor Yellow
    Write-Host "  -> (Optional) We highly recommend VS Code: https://code.visualstudio.com/" -ForegroundColor DarkGray
}

Write-Host "--------------------------------------------------------"
if ($kitchenReady) {
    Write-Host "✅ You passed inspection! Grab an apron, let's get cooking." -ForegroundColor Green
} else {
    Write-Host "❌ The Health Inspector found some missing utensils. Please install them before service!" -ForegroundColor Red
}
