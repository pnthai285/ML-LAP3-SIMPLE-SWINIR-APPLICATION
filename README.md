# **LAP 3**
## Xây dựng Ứng dụng Web Phục hồi Ảnh với SwinIR

**Đồ án**: Ứng dụng web xử lý ảnh sử dụng mô hình SwinIR (Swin Transformer for Image Restoration)
---

## Mục tiêu Bài tập

Xây dựng ứng dụng web hoàn chỉnh cho phép người dùng:
- **Tải ảnh lên** và xử lý bằng các mô hình AI tiên tiến
- **Chọn tác vụ** phục hồi ảnh phù hợp (Super Resolution, Denoising, JPEG CAR)
- **Xem kết quả** trực tiếp với so sánh trước/sau
- **Tải xuống** ảnh đã được xử lý

**Yêu cầu kỹ thuật**:
- Sử dụng Flask framework để xây dựng backend
- Tích hợp SwinIR models cho xử lý ảnh
- Thiết kế giao diện thân thiện, chuyên nghiệp
- Xử lý được nhiều định dạng ảnh (JPG, PNG, BMP, TIFF)

---

## Các Tính năng Đã triển khai

### 4 Tác vụ Xử lý Ảnh

| STT | Tác vụ | Mô tả | Model | Kết quả |
|-----|--------|-------|-------|---------|
| 1 | **Super Resolution** | Tăng độ phân giải ảnh lên 4 lần | BSRGAN (64.1 MB) | 4× độ phân giải gốc |
| 2 | **Color Denoising** | Khử nhiễu ảnh màu RGB | DFWB (116.8 MB) | Noise level: 25 |
| 3 | **Grayscale Denoising** | Khử nhiễu ảnh xám | DFWB (116.8 MB) | Noise level: 25 |
| 4 | **JPEG CAR** | Loại bỏ artifact do nén JPEG | GAN (97.9 MB) | JPEG quality: 40 |

### Khả năng Hệ thống

- **Xử lý nhanh**: 1-5 giây/ảnh (model đã cache)
- **Chất lượng cao**: Sử dụng kiến trúc Swin Transformer tiên tiến
- **Xem trước ảnh đã xử lý**: So sánh ảnh trước/sau với thống kê
- **Tải xuống dễ dàng**: Export ảnh PNG chất lượng cao

---

## Hướng dẫn Cài đặt & Chạy

### Yêu cầu Hệ thống

| Thành phần | Tối thiểu | Khuyến nghị |
|------------|-----------|-------------|
| **Python** | 3.8+ | 3.10+ (đã test trên 3.13.5) |
| **RAM** | 2 GB | 4 GB+ |
| **CPU** | 2 cores | 4+ cores |
| **Dung lượng** | 500 MB | 1 GB |
| **HĐH** | Windows/Linux/MacOS | Windows 10/11 |

### Bước 1: Clone Repository

```bash
git clone <repository-url>
cd MP-lap3
```

### Bước 2: Tạo Virtual Environment

```bash
cd web-app
python -m venv venv

# Windows PowerShell
.\venv\Scripts\Activate.ps1

# Linux/MacOS
source venv/bin/activate
```

### Bước 3: Cài đặt Dependencies

```bash
pip install -r requirements.txt
```

**Các thư viện chính**:
- `Flask 3.1.2` - Web framework
- `PyTorch 2.9.1+cpu` - Deep learning framework
- `NumPy 2.1.3` - Xử lý mảng số (⚠️ Quan trọng: dùng đúng version này)
- `Pillow 12.0.0` - Đọc/ghi ảnh
- `opencv-python 4.12.0.88` - Xử lý ảnh
- `timm 1.0.22` - Model architectures

### Bước 4: Tải Pretrained Models ⚠️ QUAN TRỌNG

**Do giới hạn kích thước của GitHub, models KHÔNG được push lên repository.**

Bạn cần tải models về thủ công:

#### Cách 1: Tự động (Khuyến nghị)
```bash
# Chạy script tự động download
.\download-models.ps1
```

#### Cách 2: Thủ công
Tải 3 files sau và đặt vào `SwinIR/model_zoo/swinir/`:

1. [003_realSR_BSRGAN_DFO_s64w8_SwinIR-M_x4_GAN.pth](https://github.com/JingyunLiang/SwinIR/releases/download/v0.0/003_realSR_BSRGAN_DFO_s64w8_SwinIR-M_x4_GAN.pth) (64.1 MB)
2. [005_colorDN_DFWB_s128w8_SwinIR-M_noise25.pth](https://github.com/JingyunLiang/SwinIR/releases/download/v0.0/005_colorDN_DFWB_s128w8_SwinIR-M_noise25.pth) (117.2 MB)
3. [006_CAR_DFWB_s126w7_SwinIR-M_jpeg40.pth](https://github.com/JingyunLiang/SwinIR/releases/download/v0.0/006_CAR_DFWB_s126w7_SwinIR-M_jpeg40.pth) (98.1 MB)

📖 **Xem chi tiết**: [SwinIR/model_zoo/swinir/DOWNLOAD_MODELS.md](SwinIR/model_zoo/swinir/DOWNLOAD_MODELS.md)

### Bước 5: Chạy Ứng dụng

```bash
# Windows PowerShell (khuyến nghị)
.\run.ps1

# Hoặc chạy trực tiếp
python app.py
```

**Truy cập tại**: http://localhost:5000

---

## Cấu trúc Project

```
MP-lap3/                              # Thư mục gốc project
├── web-app/                          # Ứng dụng Flask
│   ├── app.py                        # Flask backend (136 dòng)
│   ├── inference.py                  # Module tích hợp SwinIR (220 dòng)
│   ├── requirements.txt              # Danh sách thư viện Python
│   ├── run.ps1                       # Script khởi chạy Windows
│   ├── README.md                     # Hướng dẫn chi tiết ứng dụng
│   ├── MO_TA_UNG_DUNG.md            # Phân tích kỹ thuật chi tiết
│   ├── templates/
│   │   └── index.html               # Giao diện chính (377 dòng)
│   ├── static/
│   │   ├── style.css                # CSS styling (959 dòng)
│   │   └── script.js                # JavaScript logic (273 dòng)
│   ├── uploads/                      # Thư mục lưu ảnh tải lên tạm
│   ├── outputs/                      # Thư mục lưu ảnh đã xử lý
│   └── venv/                         # Python virtual environment
│
├── SwinIR/                           # Thư viện SwinIR gốc
│   ├── models/
│   │   └── network_swinir.py        # Kiến trúc mạng SwinIR
│   ├── model_zoo/swinir/            # Pretrained model weights
│   │   ├── 003_realSR_*.pth         # Model Super Resolution
│   │   ├── 005_colorDN_*.pth        # Model Color Denoising
│   │   └── 006_CAR_*.pth            # Model JPEG CAR
│   ├── utils/
│   │   └── util_calculate_psnr_ssim.py  # Tính PSNR/SSIM
│   └── testsets/                     # Bộ test ảnh chuẩn
│
├── questions/
│   └── questions.md                  # Câu hỏi bài tập LAP3 (4 levels)
│
├── uploads/                          # Ảnh test upload
├── paper.pdf                         # Paper SwinIR gốc (ICCV 2021)
├── .gitignore                        # Git ignore file
└── README.md                         # File này - Tổng quan project
```

---

## Hướng dẫn Sử dụng

### Quy trình Xử lý Ảnh

**Bước 1: Tải ảnh lên**
- Kéo thả hoặc click để chọn ảnh
- Định dạng hỗ trợ: JPG, PNG, BMP, TIFF
- Kích thước khuyến nghị: < 5 MB (với CPU)

**Bước 2: Chọn tác vụ**
- Chọn 1 trong 4 tác vụ có sẵn
- Mỗi tác vụ có thông số tối ưu riêng

**Bước 3: Xử lý ảnh**
- Nhấn nút "Xử lý ảnh"
- Chờ 1-5 giây (hiển thị progress bar)
- Xem trước kết quả real-time

**Bước 4: Xem kết quả**
- So sánh ảnh trước/sau side-by-side
- Kiểm tra thống kê xử lý
- Preview ở kích thước gốc

**Bước 5: Tải xuống**
- Click nút download
- Ảnh được lưu dạng PNG
- Giữ nguyên chất lượng tối đa

### Thông số Hiện tại

**Lưu ý**: Phiên bản hiện tại sử dụng tham số cố định:
- **Noise level**: 25 (chỉ có model này)
- **JPEG quality**: 40 (chỉ có model này)

---

## Thông số Kỹ thuật

### Hiệu suất

- **Cold Start**: ~3-5 giây (lần đầu load model)
- **Cached Processing**: ~1-2 giây (các lần sau)
- **Memory Usage**: 300 MB → 1.5 GB (khi xử lý)
- **Độ phân giải hỗ trợ**: Lên đến 4K (4096×4096)

### Chi tiết Models

| Model | Kiến trúc | Parameters | Phương pháp train |
|-------|-----------|------------|-------------------|
| Real SR | SwinIR-M (window=8, depth=6) | ~11M | BSRGAN + GAN |
| Color DN | SwinIR-M (window=8, depth=6) | ~11M | DFWB dataset |
| Gray DN | SwinIR-M (window=8, depth=6) | ~11M | DFWB dataset |
| JPEG CAR | SwinIR-M (window=7, depth=6) | ~11M | Synthetic + GAN |

### Công nghệ Sử dụng

**Backend**:
- Flask 3.1.2 - Web framework
- PyTorch 2.9.1 - Deep learning
- Lazy loading pattern - Tối ưu memory

**Frontend**:
- HTML5 + CSS3 + Vanilla JavaScript
- Dark theme responsive design
- SVG icons, Gradient effects

**AI Models**:
- Swin Transformer - Self-attention architecture
- Pretrained weights - Transfer learning
- CPU inference - Không cần GPU

---

## 🐛 Xử lý Lỗi Thường gặp

### 1. Lỗi Model Not Found
```bash
# Kiểm tra models có tồn tại
ls ../SwinIR/model_zoo/swinir/

# Phải thấy 3 files:
# 003_realSR_BSRGAN_DFO_s64w8_SwinIR-M_x4_GAN.pth
# 005_colorDN_DFWB_s128w8_SwinIR-M_noise25.pth
# 006_CAR_DFWB_s126w7_SwinIR-M_jpeg40.pth
```

### 2. Lỗi NumPy Compatibility
**Nguyên nhân**: NumPy 2.2.6 experimental không tương thích với PyTorch
**Giải pháp**:
```bash
pip install numpy==2.1.3 --force-reinstall
```

### 3. Lỗi Out of Memory
**Triệu chứng**: Ứng dụng crash khi xử lý ảnh lớn
**Giải pháp**:
- Giảm kích thước ảnh đầu vào (< 2 MB với CPU)
- Đóng các ứng dụng khác
- Tăng RAM nếu có thể

### 4. Xử lý Chậm
**Giải thích**:
- Lần đầu: 3-5 giây (load model vào RAM)
- Các lần sau: 1-2 giây (model đã cache)
- CPU chậm hơn GPU là bình thường

### 5. Lỗi Import Module
```bash
# Cài lại toàn bộ dependencies
pip install -r requirements.txt --force-reinstall
```

### Bật Debug Mode

Chỉnh sửa file `web-app/app.py`:
```python
app.run(host='0.0.0.0', port=5000, debug=True)
```

---

## Hạn chế Hiện tại

1. **Tham số cố định**: Chỉ có models với noise=25 và jpeg=40
2. **Chỉ CPU**: Chưa cấu hình GPU acceleration
3. **Xử lý đơn**: Chưa hỗ trợ batch processing
4. **Không lưu lịch sử**: Ảnh đã xử lý không lưu vĩnh viễn
5. **Chỉ local**: Chưa cấu hình cho production

---

## Tài liệu Tham khảo

### Tài liệu Project
- **[web-app/README.md](web-app/README.md)** - Hướng dẫn chi tiết ứng dụng

### Paper & Repository gốc
- **SwinIR Paper**: "SwinIR: Image Restoration Using Swin Transformer" (ICCV 2021)
- **GitHub**: [JingyunLiang/SwinIR](https://github.com/JingyunLiang/SwinIR)
- **Paper PDF**: Xem `paper.pdf` trong project

---

## License

Dự án này được thực hiện cho mục đích học tập.  
SwinIR models tuân theo license của repository gốc.

---