# 🚀 Hướng dẫn Git - Push Project lên Repository

## Các lệnh Git cơ bản để push project

### 1. Thêm tất cả files vào staging
```bash
git add .
```

### 2. Commit với message
```bash
git commit -m "Initial commit: SwinIR Web Application - LAP3"
```

Hoặc commit với message chi tiết hơn:
```bash
git commit -m "Initial commit: Complete SwinIR Web Application

- Flask web app với 4 tác vụ: Super Resolution, Color/Gray Denoising, JPEG CAR
- Modern UI với dark theme, responsive design
- 3 pretrained models: realSR (64MB), colorDN (117MB), JPEG CAR (98MB)
- Complete documentation (README.md + MO_TA_UNG_DUNG.md)
- Working on Python 3.13.5 with PyTorch 2.9.1+cpu, NumPy 2.1.3
- Processing time: 1-5s per image
- Tested and fully functional on Windows"
```

### 3. Kiểm tra remote repository (nếu chưa có)
```bash
git remote -v
```

### 4. Thêm remote repository (nếu chưa có)
```bash
# GitHub
git remote add origin https://github.com/username/MP-lap3.git

# GitLab
git remote add origin https://gitlab.com/username/MP-lap3.git
```

### 5. Push lên remote repository
```bash
# Push lần đầu tiên
git push -u origin dev-app

# Hoặc nếu muốn đổi branch thành main
git branch -M main
git push -u origin main
```

---

## 📋 Checklist trước khi push

- [x] ✅ Đã xóa .git lồng nhau trong SwinIR/
- [x] ✅ Đã tạo .gitignore để ignore venv/, __pycache__, uploads/, outputs/
- [x] ✅ README.md gốc đã được viết lại bằng tiếng Việt
- [x] ✅ web-app/README.md có hướng dẫn chi tiết
- [x] ✅ web-app/MO_TA_UNG_DUNG.md có phân tích kỹ thuật
- [x] ✅ Models đã có trong SwinIR/model_zoo/swinir/
- [x] ✅ Code đã test và chạy thành công

---

## 🔍 Kiểm tra files sẽ được commit

```bash
# Xem files sẽ được commit
git status

# Xem chi tiết những thay đổi
git diff

# Xem files đã được staged
git diff --staged
```

---

## 📦 Nội dung sẽ được push

```
MP-lap3/
├── .gitignore                    # ✅ Ignore venv, __pycache__, uploads, outputs
├── README.md                     # ✅ Mô tả toàn bộ project (tiếng Việt)
├── paper.pdf                     # ✅ SwinIR paper gốc
├── questions/
│   └── questions.md             # ✅ Câu hỏi LAP3
├── SwinIR/                       # ✅ Thư viện SwinIR gốc
│   ├── models/
│   ├── model_zoo/swinir/        # ✅ 3 pretrained models (279 MB)
│   ├── testsets/                # ✅ Test images
│   └── utils/
├── web-app/                      # ✅ Ứng dụng Flask
│   ├── app.py                   # ✅ Backend
│   ├── inference.py             # ✅ SwinIR integration
│   ├── requirements.txt         # ✅ Dependencies
│   ├── run.ps1                  # ✅ Windows script
│   ├── README.md                # ✅ Hướng dẫn chi tiết
│   ├── MO_TA_UNG_DUNG.md       # ✅ Phân tích kỹ thuật
│   ├── templates/
│   │   └── index.html          # ✅ UI
│   ├── static/
│   │   ├── style.css           # ✅ Styling
│   │   └── script.js           # ✅ Frontend logic
│   ├── uploads/.gitkeep         # ✅ Keep folder structure
│   └── outputs/.gitkeep         # ✅ Keep folder structure
└── uploads/.gitkeep             # ✅ Keep folder structure
```

**Files KHÔNG được push** (do .gitignore):
- ❌ `venv/` - Virtual environment
- ❌ `__pycache__/` - Python cache
- ❌ `*.pyc, *.pyo` - Compiled Python
- ❌ `web-app/uploads/*` - Uploaded images (chỉ giữ .gitkeep)
- ❌ `web-app/outputs/*` - Processed images (chỉ giữ .gitkeep)
- ❌ `.vscode/` - VS Code settings
- ❌ `*.log` - Log files

---

## 🎯 Kích thước Repository

**Ước tính tổng kích thước**: ~300-350 MB
- SwinIR models: ~279 MB
- SwinIR testsets: ~20 MB
- Code + docs: ~1-2 MB
- Paper PDF: ~5 MB

**Lưu ý**: GitHub có giới hạn file 100 MB, nhưng các model files của chúng ta đều < 120 MB nên không vấn đề gì.

---

## ⚠️ Lưu ý quan trọng

1. **Models được push lên**: Do .gitignore có dòng `!SwinIR/model_zoo/swinir/*.pth`, các pretrained models SẼ được push lên.

2. **Không push venv**: Virtual environment không được push, người clone về cần tự tạo lại.

3. **Không push uploads/outputs**: Chỉ push cấu trúc thư mục, không push nội dung.

4. **Branch name**: Hiện tại đang ở branch `dev-app`, có thể đổi sang `main` hoặc `master` nếu cần.

---

## 🔄 Clone lại project từ đầu

Khi ai đó clone project về, họ cần làm:

```bash
# Clone repository
git clone <repository-url>
cd MP-lap3

# Tạo virtual environment
cd web-app
python -m venv venv

# Activate venv
.\venv\Scripts\Activate.ps1  # Windows

# Cài đặt dependencies
pip install -r requirements.txt

# Chạy ứng dụng
.\run.ps1
```

---

## ✅ Sẵn sàng Push!

Bây giờ bạn có thể chạy các lệnh sau để push:

```bash
git add .
git commit -m "Initial commit: SwinIR Web Application - LAP3"
git push -u origin dev-app
```

🎉 **Chúc mừng! Project của bạn đã sẵn sàng để chia sẻ!**
