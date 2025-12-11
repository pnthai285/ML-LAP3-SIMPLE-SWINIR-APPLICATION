# Hướng dẫn Tải Pretrained Models

## ⚠️ Quan trọng

Do giới hạn kích thước file của GitHub (100 MB), các pretrained models **KHÔNG** được đẩy lên repository. Bạn cần tải models về thủ công.

---

## Models Cần thiết

Ứng dụng cần 3 pretrained models sau trong thư mục `SwinIR/model_zoo/swinir/`:

| STT | File | Kích thước | Tác vụ |
|-----|------|------------|--------|
| 1 | `003_realSR_BSRGAN_DFO_s64w8_SwinIR-M_x4_GAN.pth` | 64.1 MB | Super Resolution |
| 2 | `005_colorDN_DFWB_s128w8_SwinIR-M_noise25.pth` | 117.2 MB | Color Denoising |
| 3 | `006_CAR_DFWB_s126w7_SwinIR-M_jpeg40.pth` | 98.1 MB | JPEG Artifact Removal |

**Tổng dung lượng**: ~279 MB

---
## Cách 1:
### Bước 1: Tải file từ Google Drive

1. **Real SR Model** (64.1 MB)
   - [Download 003_realSR_BSRGAN_DFO_s64w8_SwinIR-M_x4_GAN.pth](https://github.com/JingyunLiang/SwinIR/releases/download/v0.0/003_realSR_BSRGAN_DFO_s64w8_SwinIR-M_x4_GAN.pth)

2. **Color Denoising Model** (117.2 MB)
   - [Download 005_colorDN_DFWB_s128w8_SwinIR-M_noise25.pth](https://github.com/JingyunLiang/SwinIR/releases/download/v0.0/005_colorDN_DFWB_s128w8_SwinIR-M_noise25.pth)

3. **JPEG CAR Model** (98.1 MB)
   - [Download 006_CAR_DFWB_s126w7_SwinIR-M_jpeg40.pth](https://github.com/JingyunLiang/SwinIR/releases/download/v0.0/006_CAR_DFWB_s126w7_SwinIR-M_jpeg40.pth)

### Bước 2: Di chuyển vào thư mục đúng

```bash
# Windows PowerShell
Move-Item -Path "Downloads\003_realSR_*.pth" -Destination "MP-lap3\SwinIR\model_zoo\swinir\"
Move-Item -Path "Downloads\005_colorDN_*.pth" -Destination "MP-lap3\SwinIR\model_zoo\swinir\"
Move-Item -Path "Downloads\006_CAR_*.pth" -Destination "MP-lap3\SwinIR\model_zoo\swinir\"

# Linux/MacOS
mv ~/Downloads/003_realSR_*.pth ./SwinIR/model_zoo/swinir/
mv ~/Downloads/005_colorDN_*.pth ./SwinIR/model_zoo/swinir/
mv ~/Downloads/006_CAR_*.pth ./SwinIR/model_zoo/swinir/
```

### Bước 3: Kiểm tra

```bash
# Windows
dir SwinIR\model_zoo\swinir\

# Linux/MacOS
ls -lh SwinIR/model_zoo/swinir/
```

Phải thấy 3 files `.pth` như trên.

---

## Cách 2: Download bằng Script (Tự động)

### Windows PowerShell

Tạo file `download-models.ps1`:

```powershell
# Download Pretrained Models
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

foreach ($model in $models) {
    $outputPath = Join-Path $destPath $model.name
    
    if (Test-Path $outputPath) {
        Write-Host "✓ Already exists: $($model.name)" -ForegroundColor Green
    } else {
        Write-Host "⬇ Downloading: $($model.name)..." -ForegroundColor Yellow
        Invoke-WebRequest -Uri $model.url -OutFile $outputPath
        Write-Host "✓ Downloaded: $($model.name)" -ForegroundColor Green
    }
}

Write-Host "`n✅ All models downloaded!" -ForegroundColor Green
```

Chạy:
```powershell
.\download-models.ps1
```

### Linux/MacOS (Bash)

```bash
#!/bin/bash

cd SwinIR/model_zoo/swinir

# Download models
wget https://github.com/JingyunLiang/SwinIR/releases/download/v0.0/003_realSR_BSRGAN_DFO_s64w8_SwinIR-M_x4_GAN.pth
wget https://github.com/JingyunLiang/SwinIR/releases/download/v0.0/005_colorDN_DFWB_s128w8_SwinIR-M_noise25.pth
wget https://github.com/JingyunLiang/SwinIR/releases/download/v0.0/006_CAR_DFWB_s126w7_SwinIR-M_jpeg40.pth

echo "✅ All models downloaded!"
```

---

## **Xác nhận Cài đặt**

Chạy script kiểm tra:

```python
# check_models.py
import os
from pathlib import Path

models = {
    "003_realSR_BSRGAN_DFO_s64w8_SwinIR-M_x4_GAN.pth": 67_200_000,
    "005_colorDN_DFWB_s128w8_SwinIR-M_noise25.pth": 122_900_000,
    "006_CAR_DFWB_s126w7_SwinIR-M_jpeg40.pth": 102_900_000
}

model_dir = Path("SwinIR/model_zoo/swinir")
all_ok = True

for model_name, expected_size in models.items():
    model_path = model_dir / model_name
    if model_path.exists():
        actual_size = model_path.stat().st_size
        if actual_size > expected_size * 0.9:  # Allow 10% variance
            print(f"✓ {model_name} - OK ({actual_size / 1024 / 1024:.1f} MB)")
        else:
            print(f"✗ {model_name} - File too small!")
            all_ok = False
    else:
        print(f"✗ {model_name} - NOT FOUND")
        all_ok = False

if all_ok:
    print("\n✅ All models are ready!")
else:
    print("\n❌ Some models are missing or corrupted!")
```

Chạy:
```bash
python check_models.py
```

---

## Xử lý Lỗi

### Lỗi: "Model not found"

**Nguyên nhân**: Models chưa được tải về hoặc đặt sai thư mục.

**Giải pháp**: 
```bash
# Kiểm tra models có tồn tại
ls SwinIR/model_zoo/swinir/

# Phải thấy 3 files .pth
```

### Lỗi: "File corrupted" hoặc "Unexpected key in state_dict"

**Nguyên nhân**: File download bị lỗi hoặc chưa hoàn thành.

**Giải pháp**: Xóa file và tải lại
```bash
rm SwinIR/model_zoo/swinir/*.pth
# Rồi tải lại bằng script trên
```

---

## Tài liệu Tham khảo

- **SwinIR GitHub**: https://github.com/JingyunLiang/SwinIR
- **Pretrained Models**: https://github.com/JingyunLiang/SwinIR/releases

---

## Lưu ý

1. **Không commit models**: Models đã được thêm vào `.gitignore`, không push lên Git.
2. **Tải 1 lần duy nhất**: Sau khi tải xong, models sẽ được cache cho các lần chạy sau.
3. **Internet cần thiết**: Lần đầu cài đặt cần kết nối Internet để tải models.
