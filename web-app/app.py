import os
import sys
from flask import Flask, render_template, request, send_file, jsonify
from werkzeug.utils import secure_filename
import uuid
from pathlib import Path

# Add SwinIR to path
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'SwinIR'))

# Lazy import to avoid startup crash
restore_image = None

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

# Use absolute paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
app.config['UPLOAD_FOLDER'] = os.path.join(BASE_DIR, 'uploads')
app.config['OUTPUT_FOLDER'] = os.path.join(BASE_DIR, 'outputs')

# Create necessary folders
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
os.makedirs(app.config['OUTPUT_FOLDER'], exist_ok=True)

ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'bmp', 'tiff'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/')
def index():
    """Main page"""
    return render_template('index.html')

@app.route('/restore', methods=['POST'])
def restore():
    """Process image restoration"""
    try:
        # Lazy load inference module
        global restore_image
        if restore_image is None:
            try:
                from inference import restore_image as ri
                restore_image = ri
                print("✓ Inference module loaded successfully")
            except Exception as e:
                print(f"✗ Failed to load inference module: {e}")
                import traceback
                traceback.print_exc()
                return jsonify({'error': f'Failed to load AI model: {str(e)}'}), 500
        
        # Check if file is uploaded
        if 'image' not in request.files:
            return jsonify({'error': 'No image uploaded'}), 400
        
        file = request.files['image']
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        if not allowed_file(file.filename):
            return jsonify({'error': 'Invalid file type. Allowed: PNG, JPG, JPEG, BMP, TIFF'}), 400
        
        # Get task parameters
        task = request.form.get('task', 'real_sr')
        noise_level = int(request.form.get('noise', 25))  # Chỉ có model noise25
        jpeg_quality = int(request.form.get('jpeg', 40))   # Chỉ có model jpeg40
        
        # Save uploaded file
        filename = secure_filename(file.filename)
        unique_id = str(uuid.uuid4())
        input_path = os.path.join(app.config['UPLOAD_FOLDER'], f"{unique_id}_{filename}")
        file.save(input_path)
        
        # Process image
        output_filename = f"restored_{unique_id}.png"
        output_path = os.path.join(app.config['OUTPUT_FOLDER'], output_filename)
        
        print(f"🖼️  Processing: {filename}")
        print(f"🎯 Task: {task}")
        
        success = restore_image(
            input_path=input_path,
            output_path=output_path,
            task=task,
            noise_level=noise_level,
            jpeg_quality=jpeg_quality
        )
        
        print(f"{'✅' if success else '❌'} Processing {'completed' if success else 'failed'}")
        
        if not success:
            return jsonify({'error': 'Failed to process image. Check server logs.'}), 500
        
        return jsonify({
            'success': True,
            'output_url': f'/download/{output_filename}'
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/download/<filename>')
def download(filename):
    """Download processed image"""
    try:
        file_path = os.path.join(app.config['OUTPUT_FOLDER'], filename)
        if not os.path.exists(file_path):
            return jsonify({'error': 'File not found'}), 404
        return send_file(file_path, mimetype='image/png')
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/cleanup', methods=['POST'])
def cleanup():
    """Clean up old files"""
    try:
        # Clean uploads folder
        for f in os.listdir(app.config['UPLOAD_FOLDER']):
            os.remove(os.path.join(app.config['UPLOAD_FOLDER'], f))
        
        # Clean outputs folder
        for f in os.listdir(app.config['OUTPUT_FOLDER']):
            os.remove(os.path.join(app.config['OUTPUT_FOLDER'], f))
        
        return jsonify({'success': True})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    print("🚀 Starting SwinIR Web App...")
    print("📂 Upload folder:", app.config['UPLOAD_FOLDER'])
    print("📂 Output folder:", app.config['OUTPUT_FOLDER'])
    print("🌐 Access at: http://localhost:5000")
    app.run(debug=True, host='0.0.0.0', port=5000)
