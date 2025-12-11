// Global state
let selectedFile = null;
let currentTask = 'real_sr';

// DOM Elements
const uploadArea = document.getElementById('uploadArea');
const imageInput = document.getElementById('imageInput');
const previewImage = document.getElementById('previewImage');
const filenameDisplay = document.getElementById('filenameDisplay');
const processBtn = document.getElementById('processBtn');
const resultSection = document.getElementById('resultSection');
const originalImage = document.getElementById('originalImage');
const restoredImage = document.getElementById('restoredImage');
const downloadBtn = document.getElementById('downloadBtn');
const resetBtn = document.getElementById('resetBtn');
const errorMessage = document.getElementById('errorMessage');
const errorText = document.getElementById('errorText');
const noiseGroup = document.getElementById('noiseGroup');
const jpegGroup = document.getElementById('jpegGroup');

// Initialize
document.addEventListener('DOMContentLoaded', () => {
    setupEventListeners();
    updateAdvancedOptions();
    checkGPUStatus();
});

function setupEventListeners() {
    // Upload area click
    uploadArea.addEventListener('click', (e) => {
        // Don't trigger if clicking the change button
        if (!e.target.closest('.btn-change-image')) {
            imageInput.click();
        }
    });

    // File input change
    imageInput.addEventListener('change', (e) => {
        handleFileSelect(e.target.files[0]);
    });
    
    // Change image button
    const changeImageBtn = document.querySelector('.btn-change-image');
    if (changeImageBtn) {
        changeImageBtn.addEventListener('click', (e) => {
            e.stopPropagation();
            imageInput.click();
        });
    }

    // Drag and drop
    uploadArea.addEventListener('dragover', (e) => {
        e.preventDefault();
        uploadArea.classList.add('dragover');
    });

    uploadArea.addEventListener('dragleave', () => {
        uploadArea.classList.remove('dragover');
    });

    uploadArea.addEventListener('drop', (e) => {
        e.preventDefault();
        uploadArea.classList.remove('dragover');
        handleFileSelect(e.dataTransfer.files[0]);
    });

    // Task selection
    document.querySelectorAll('input[name="task"]').forEach(radio => {
        radio.addEventListener('change', (e) => {
            currentTask = e.target.value;
            updateAdvancedOptions();
        });
    });

    // Process button
    processBtn.addEventListener('click', processImage);

    // Reset button
    resetBtn.addEventListener('click', resetApp);
}

function handleFileSelect(file) {
    if (!file) return;

    // Validate file type
    const validTypes = ['image/png', 'image/jpeg', 'image/jpg', 'image/bmp', 'image/tiff'];
    if (!validTypes.includes(file.type)) {
        showError('Định dạng file không hợp lệ. Chỉ chấp nhận: PNG, JPG, JPEG, BMP, TIFF');
        return;
    }

    // Validate file size (16MB)
    if (file.size > 16 * 1024 * 1024) {
        showError('File quá lớn. Kích thước tối đa: 16MB');
        return;
    }

    selectedFile = file;

    // Show preview
    const reader = new FileReader();
    reader.onload = (e) => {
        const uploadPlaceholder = document.querySelector('.upload-placeholder');
        const previewContainer = document.querySelector('.preview-container');
        
        if (uploadPlaceholder && previewContainer) {
            uploadPlaceholder.style.display = 'none';
            previewContainer.style.display = 'block';
            previewImage.src = e.target.result;
        }
        
        const filenameText = document.getElementById('filenameText');
        if (filenameText) {
            filenameText.textContent = `${file.name} (${formatFileSize(file.size)})`;
        }
        filenameDisplay.style.display = 'flex';
        
        processBtn.disabled = false;
    };
    reader.readAsDataURL(file);
}

function updateAdvancedOptions() {
    // Hide all options first
    if (noiseGroup) noiseGroup.style.display = 'none';
    if (jpegGroup) jpegGroup.style.display = 'none';

    // Show relevant options
    if (currentTask === 'gray_dn' || currentTask === 'color_dn') {
        if (noiseGroup) noiseGroup.style.display = 'block';
    } else if (currentTask === 'jpeg_car') {
        if (jpegGroup) jpegGroup.style.display = 'block';
    }
}

async function processImage() {
    if (!selectedFile) {
        showError('Vui lòng chọn ảnh trước');
        return;
    }

    // Show loading state
    const startTime = Date.now();
    processBtn.disabled = true;
    document.querySelector('.btn-text').style.display = 'none';
    document.querySelector('.btn-loader').style.display = 'flex';
    
    const progressInfo = document.getElementById('progressInfo');
    if (progressInfo) {
        progressInfo.style.display = 'block';
    }

    try {
        // Prepare form data
        const formData = new FormData();
        formData.append('image', selectedFile);
        formData.append('task', currentTask);
        
        if (currentTask === 'gray_dn' || currentTask === 'color_dn') {
            const noiseLevel = document.getElementById('noiseLevel');
            if (noiseLevel) {
                formData.append('noise', noiseLevel.value);
            }
        } else if (currentTask === 'jpeg_car') {
            const jpegQuality = document.getElementById('jpegQuality');
            if (jpegQuality) {
                formData.append('jpeg', jpegQuality.value);
            }
        }

        // Send request
        const response = await fetch('/restore', {
            method: 'POST',
            body: formData
        });

        const result = await response.json();

        if (!response.ok) {
            throw new Error(result.error || 'Có lỗi xảy ra khi xử lý ảnh');
        }

        // Calculate processing time
        const processingTime = ((Date.now() - startTime) / 1000).toFixed(2);
        
        // Show result
        originalImage.src = previewImage.src;
        restoredImage.src = result.output_url;
        downloadBtn.href = result.output_url;
        downloadBtn.download = `restored_${selectedFile.name}`;
        
        // Update stats
        const img = new Image();
        img.onload = function() {
            document.getElementById('originalSize').textContent = `${previewImage.naturalWidth} × ${previewImage.naturalHeight}`;
            document.getElementById('restoredSize').textContent = `${this.width} × ${this.height}`;
            document.getElementById('processingTime').textContent = `${processingTime}s`;
        };
        img.src = result.output_url;
        
        resultSection.style.display = 'block';
        resultSection.scrollIntoView({ behavior: 'smooth' });

    } catch (error) {
        showError(error.message);
    } finally {
        // Reset button state
        processBtn.disabled = false;
        document.querySelector('.btn-text').style.display = 'inline';
        document.querySelector('.btn-loader').style.display = 'none';
        
        const progressInfo = document.getElementById('progressInfo');
        if (progressInfo) {
            progressInfo.style.display = 'none';
        }
    }
}

function resetApp() {
    // Reset state
    selectedFile = null;
    currentTask = 'real_sr';

    // Reset UI
    const uploadPlaceholder = document.querySelector('.upload-placeholder');
    const previewContainer = document.querySelector('.preview-container');
    
    if (uploadPlaceholder && previewContainer) {
        uploadPlaceholder.style.display = 'block';
        previewContainer.style.display = 'none';
    }
    
    previewImage.src = '';
    filenameDisplay.style.display = 'none';
    resultSection.style.display = 'none';
    processBtn.disabled = true;
    imageInput.value = '';

    // Reset task selection
    document.querySelector('input[name="task"][value="real_sr"]').checked = true;
    updateAdvancedOptions();
    
    // Scroll to top
    window.scrollTo({ top: 0, behavior: 'smooth' });

    // Scroll to top
    window.scrollTo({ top: 0, behavior: 'smooth' });
}

function showError(message) {
    errorText.textContent = message;
    errorMessage.style.display = 'flex';
    
    // Auto hide after 5 seconds
    setTimeout(() => {
        closeError();
    }, 5000);
}

function closeError() {
    errorMessage.style.display = 'none';
}

function formatFileSize(bytes) {
    if (bytes === 0) return '0 Bytes';
    const k = 1024;
    const sizes = ['Bytes', 'KB', 'MB'];
    const i = Math.floor(Math.log(bytes) / Math.log(k));
    return Math.round(bytes / Math.pow(k, i) * 100) / 100 + ' ' + sizes[i];
}

async function checkGPUStatus() {
    const gpuStatus = document.getElementById('gpuStatus');
    
    // Simple check - in real app, this would ping backend
    setTimeout(() => {
        // For now, just show CPU/GPU based on common detection
        const hasGPU = navigator.gpu !== undefined;
        gpuStatus.textContent = hasGPU ? 'Available ✓' : 'CPU Mode';
        gpuStatus.style.color = hasGPU ? 'var(--success-color)' : 'var(--text-muted)';
    }, 500);
}

// Prevent accidental page leave
window.addEventListener('beforeunload', (e) => {
    if (selectedFile && !resultSection.style.display) {
        e.preventDefault();
        e.returnValue = '';
    }
});
