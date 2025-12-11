import os
import sys
import warnings

# Suppress NumPy warnings
warnings.filterwarnings('ignore', category=RuntimeWarning)
os.environ['PYTHONWARNINGS'] = 'ignore'

# Add SwinIR to path first
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'SwinIR'))

# Import with error handling
try:
    from PIL import Image
    import torch
    import numpy as np
    import argparse
    from collections import OrderedDict
    from main_test_swinir import define_model, setup, test
    IMPORTS_OK = True
except Exception as e:
    print(f"Warning: Failed to import dependencies: {e}")
    IMPORTS_OK = False
    Image = None
    torch = None
    np = None

# Model paths
MODEL_DIR = os.path.join(os.path.dirname(__file__), '..', 'SwinIR', 'model_zoo', 'swinir')

MODEL_PATHS = {
    'real_sr': {
        4: '003_realSR_BSRGAN_DFO_s64w8_SwinIR-M_x4_GAN.pth'
    },
    'gray_dn': {
        25: '005_colorDN_DFWB_s128w8_SwinIR-M_noise25.pth',  # Sử dụng color model cho gray
    },
    'color_dn': {
        25: '005_colorDN_DFWB_s128w8_SwinIR-M_noise25.pth',
    },
    'jpeg_car': {
        40: '006_CAR_DFWB_s126w7_SwinIR-M_jpeg40.pth',
    }
}

# Global model cache
_model_cache = {}
_device = None

def get_model(task, noise_level=25, jpeg_quality=40):
    """Load model with caching"""
    global _device
    
    if not IMPORTS_OK:
        raise RuntimeError("Dependencies not loaded properly")
    
    # Initialize device
    if _device is None:
        _device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
        print(f"🖥️  Using device: {_device}")
    
    # Determine model path
    if task == 'real_sr':
        scale = 4
        model_file = MODEL_PATHS[task][4]
    elif task in ['gray_dn', 'color_dn']:
        scale = 1
        # Chỉ có model noise=25, luôn dùng 25
        noise_level = 25
        model_file = MODEL_PATHS[task][25]
    elif task == 'jpeg_car':
        scale = 1
        # Chỉ có model jpeg=40, luôn dùng 40
        jpeg_quality = 40
        model_file = MODEL_PATHS[task][40]
    else:
        raise ValueError(f"Unknown task: {task}")
    
    model_path = os.path.join(MODEL_DIR, model_file)
    
    # Check cache
    if model_path in _model_cache:
        print(f"✓ Using cached model: {model_file}")
        return _model_cache[model_path], scale
    
    # Load model
    print(f"⏳ Loading model: {model_file}")
    
    if not os.path.exists(model_path):
        raise FileNotFoundError(f"Model not found: {model_path}\nPlease download models first!")
    
    # Create args
    parser = argparse.ArgumentParser()
    parser.add_argument('--task', type=str, default=task)
    parser.add_argument('--scale', type=int, default=scale)
    parser.add_argument('--noise', type=int, default=noise_level)
    parser.add_argument('--jpeg', type=int, default=jpeg_quality)
    parser.add_argument('--training_patch_size', type=int, default=128)
    parser.add_argument('--large_model', action='store_true')
    parser.add_argument('--model_path', type=str, default=model_path)
    parser.add_argument('--folder_lq', type=str, default=None)
    parser.add_argument('--folder_gt', type=str, default=None)
    parser.add_argument('--tile', type=int, default=None)
    parser.add_argument('--tile_overlap', type=int, default=32)
    
    args = parser.parse_args([])
    args.task = task
    args.scale = scale
    args.model_path = model_path
    
    # Load model
    model = define_model(args)
    model.eval()
    model = model.to(_device)
    
    # Cache model
    _model_cache[model_path] = model
    print(f"✓ Model loaded successfully")
    
    return model, scale

def restore_image(input_path, output_path, task='real_sr', noise_level=15, jpeg_quality=40):
    """
    Restore image using SwinIR
    
    Args:
        input_path: Path to input image
        output_path: Path to save output image
        task: Task type ('real_sr', 'gray_dn', 'color_dn', 'jpeg_car')
        noise_level: Noise level for denoising (15, 25, 50)
        jpeg_quality: JPEG quality for artifact removal (10, 20, 30, 40)
    
    Returns:
        True if successful, False otherwise
    """
    if not IMPORTS_OK:
        print("❌ Dependencies not loaded properly")
        return False
    
    try:
        print(f"\n{'='*60}")
        print(f"🖼️  Processing Image")
        print(f"{'='*60}")
        print(f"📥 Input: {input_path}")
        print(f"📤 Output: {output_path}")
        print(f"🎯 Task: {task}")
        
        # Load model
        model, scale = get_model(task, noise_level, jpeg_quality)
        
        # Get window size
        window_size = 8
        
        # Read image
        print(f"📖 Reading image...")
        img_pil = Image.open(input_path).convert('RGB')
        img_lq = np.array(img_pil).astype(np.float32) / 255.0
        print(f"   Original size: {img_lq.shape[1]}x{img_lq.shape[0]}")
        
        # Convert to tensor: HWC-RGB to CHW-RGB
        img_lq = np.transpose(img_lq, (2, 0, 1))
        img_lq = torch.from_numpy(img_lq).float().unsqueeze(0).to(_device)
        
        # Inference
        print(f"⚙️  Processing...")
        with torch.no_grad():
            # Pad to window_size multiple
            _, _, h_old, w_old = img_lq.size()
            h_pad = (h_old // window_size + 1) * window_size - h_old
            w_pad = (w_old // window_size + 1) * window_size - w_old
            img_lq = torch.cat([img_lq, torch.flip(img_lq, [2])], 2)[:, :, :h_old + h_pad, :]
            img_lq = torch.cat([img_lq, torch.flip(img_lq, [3])], 3)[:, :, :, :w_old + w_pad]
            
            # Create args for test function
            test_args = argparse.Namespace(
                task=task,
                scale=scale,
                noise=noise_level,
                jpeg=jpeg_quality,
                tile=None,
                tile_overlap=32
            )
            
            # Run model
            output = test(img_lq, model, test_args, window_size)
            
            # Remove padding
            output = output[..., :h_old * scale, :w_old * scale]
        
        # Convert back to image
        output = output.data.squeeze().float().cpu().clamp_(0, 1).numpy()
        if output.ndim == 3:
            output = np.transpose(output, (1, 2, 0))  # CHW-RGB to HWC-RGB
        output = (output * 255.0).round().astype(np.uint8)
        
        # Save image using Pillow
        output_img = Image.fromarray(output)
        output_img.save(output_path)
        print(f"✅ Image saved: {output.shape[1]}x{output.shape[0]}")
        print(f"{'='*60}\n")
        
        return True
    
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        import traceback
        traceback.print_exc()
        return False

# Test function
if __name__ == '__main__':
    test_input = '../SwinIR/testsets/Set5/LR_bicubic/X4/baby.png'
    test_output = 'test_output.png'
    
    if os.path.exists(test_input):
        print("🧪 Running test...")
        success = restore_image(test_input, test_output, task='real_sr')
        if success:
            print(f"✅ Test passed! Check {test_output}")
        else:
            print("❌ Test failed!")
    else:
        print(f"❌ Test image not found: {test_input}")
