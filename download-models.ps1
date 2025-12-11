# Download Pretrained Models Script
# Run this after cloning the repository

$models = @(
    @{
        name = "003_realSR_BSRGAN_DFO_s64w8_SwinIR-M_x4_GAN.pth"
        url = "https://github.com/JingyunLiang/SwinIR/releases/download/v0.0/003_realSR_BSRGAN_DFO_s64w8_SwinIR-M_x4_GAN.pth"
    },
    @{
        name = "005_colorDN_DFWB_s128w8_SwinIR-M_noise25.pth"
        url = "https://github.com/JingyunLiang/SwinIR/releases/download/v0.0/005_colorDN_DFWB_s128w8_SwinIR-M_noise25.pth"
    },
    @{
        name = "006_CAR_DFWB_s126w7_SwinIR-M_jpeg40.pth"
        url = "https://github.com/JingyunLiang/SwinIR/releases/download/v0.0/006_CAR_DFWB_s126w7_SwinIR-M_jpeg40.pth"
    }
)

$destPath = "SwinIR\model_zoo\swinir"

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  Downloading SwinIR Pretrained Models" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Create directory if not exists
if (-not (Test-Path $destPath)) {
    New-Item -ItemType Directory -Path $destPath -Force | Out-Null
    Write-Host "✓ Created directory: $destPath" -ForegroundColor Green
}

$total = $models.Count
$current = 0

foreach ($model in $models) {
    $current++
    $outputPath = Join-Path $destPath $model.name
    
    Write-Host "[$current/$total] " -NoNewline -ForegroundColor Yellow
    
    if (Test-Path $outputPath) {
        $size = (Get-Item $outputPath).Length / 1MB
        Write-Host "Already exists: $($model.name) ($($size.ToString('0.0')) MB)" -ForegroundColor Green
    } else {
        Write-Host "Downloading: $($model.name)..." -ForegroundColor Yellow
        try {
            # Show progress
            $ProgressPreference = 'Continue'
            Invoke-WebRequest -Uri $model.url -OutFile $outputPath
            
            $size = (Get-Item $outputPath).Length / 1MB
            Write-Host "  ✓ Downloaded successfully ($($size.ToString('0.0')) MB)" -ForegroundColor Green
        } catch {
            Write-Host "  ✗ Failed to download: $($_.Exception.Message)" -ForegroundColor Red
        }
    }
    Write-Host ""
}

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  Checking Models..." -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

$allOk = $true
foreach ($model in $models) {
    $outputPath = Join-Path $destPath $model.name
    if (Test-Path $outputPath) {
        $size = (Get-Item $outputPath).Length / 1MB
        Write-Host "✓ $($model.name) - OK ($($size.ToString('0.0')) MB)" -ForegroundColor Green
    } else {
        Write-Host "✗ $($model.name) - MISSING" -ForegroundColor Red
        $allOk = $false
    }
}

Write-Host ""
if ($allOk) {
    Write-Host "========================================" -ForegroundColor Green
    Write-Host "  ✅ All models downloaded successfully!" -ForegroundColor Green
    Write-Host "========================================" -ForegroundColor Green
    Write-Host ""
    Write-Host "You can now run the application:" -ForegroundColor Yellow
    Write-Host "  cd web-app" -ForegroundColor Cyan
    Write-Host "  .\run.ps1" -ForegroundColor Cyan
} else {
    Write-Host "========================================" -ForegroundColor Red
    Write-Host "  ❌ Some models are missing!" -ForegroundColor Red
    Write-Host "========================================" -ForegroundColor Red
    Write-Host ""
    Write-Host "Please re-run this script or download manually from:" -ForegroundColor Yellow
    Write-Host "  https://github.com/JingyunLiang/SwinIR/releases" -ForegroundColor Cyan
}
