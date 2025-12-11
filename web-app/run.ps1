# Script to run SwinIR Web App
# Usage: ./run.ps1

Write-Host "🚀 Starting SwinIR Web App..." -ForegroundColor Cyan
Write-Host ""

# Check Python
Write-Host "🔍 Checking Python..." -ForegroundColor Yellow
$pythonVersion = python --version 2>&1
if ($LASTEXITCODE -ne 0) {
    Write-Host "❌ Python not found. Please install Python 3.8+" -ForegroundColor Red
    exit 1
}
Write-Host "✓ $pythonVersion" -ForegroundColor Green

# Check if in correct directory
if (-not (Test-Path "app.py")) {
    Write-Host "❌ Please run this script from the web-app directory" -ForegroundColor Red
    exit 1
}

# Check dependencies
Write-Host ""
Write-Host "🔍 Checking dependencies..." -ForegroundColor Yellow
$flaskInstalled = python -c "import flask" 2>&1
if ($LASTEXITCODE -ne 0) {
    Write-Host "📦 Installing dependencies..." -ForegroundColor Yellow
    pip install -r requirements.txt
    if ($LASTEXITCODE -ne 0) {
        Write-Host "❌ Failed to install dependencies" -ForegroundColor Red
        exit 1
    }
}
Write-Host "✓ Dependencies OK" -ForegroundColor Green

# Check models
Write-Host ""
Write-Host "🔍 Checking models..." -ForegroundColor Yellow
$modelDir = "..\SwinIR\model_zoo\swinir"
if (-not (Test-Path $modelDir)) {
    Write-Host "⚠️  Model directory not found: $modelDir" -ForegroundColor Yellow
    Write-Host "📥 Please download models first:" -ForegroundColor Yellow
    Write-Host "   cd ..\SwinIR" -ForegroundColor Cyan
    Write-Host "   bash download-weights.sh" -ForegroundColor Cyan
    Write-Host ""
    $continue = Read-Host "Continue anyway? (y/n)"
    if ($continue -ne "y") {
        exit 1
    }
} else {
    $modelCount = (Get-ChildItem $modelDir -Filter "*.pth").Count
    Write-Host "✓ Found $modelCount model(s)" -ForegroundColor Green
}

# Create necessary directories
Write-Host ""
Write-Host "📁 Creating directories..." -ForegroundColor Yellow
@("uploads", "outputs") | ForEach-Object {
    if (-not (Test-Path $_)) {
        New-Item -ItemType Directory -Path $_ | Out-Null
        Write-Host "✓ Created $_" -ForegroundColor Green
    }
}

# Run app
Write-Host ""
Write-Host "="*60 -ForegroundColor Cyan
Write-Host "🌐 Starting Flask server..." -ForegroundColor Cyan
Write-Host "📍 URL: http://localhost:5000" -ForegroundColor Green
Write-Host "🛑 Press Ctrl+C to stop" -ForegroundColor Yellow
Write-Host "="*60 -ForegroundColor Cyan
Write-Host ""

python app.py
