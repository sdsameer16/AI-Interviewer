"""
Script to create a sample avatar face image for testing
Run this to generate a placeholder avatar if you don't have one
"""

import os
import sys
from pathlib import Path

def create_sample_avatar():
    """Create a simple test avatar image"""
    try:
        from PIL import Image, ImageDraw, ImageFont
    except ImportError:
        print("ERROR: Pillow not installed. Install with: pip install Pillow")
        return False
    
    # Create avatar directory if it doesn't exist
    avatar_dir = Path(__file__).parent / "assets"
    avatar_dir.mkdir(exist_ok=True)
    
    avatar_path = avatar_dir / "avatar_face.png"
    
    # Create a simple avatar image (512x512)
    img = Image.new('RGB', (512, 512), color='white')
    draw = ImageDraw.Draw(img)
    
    # Draw simple face
    # Head (circle)
    draw.ellipse([100, 50, 412, 362], fill='#FFD1B3', outline='black', width=2)
    
    # Eyes
    draw.ellipse([180, 180, 220, 220], fill='white', outline='black', width=1)
    draw.ellipse([292, 180, 332, 220], fill='white', outline='black', width=1)
    
    # Pupils
    draw.ellipse([190, 190, 210, 210], fill='black')
    draw.ellipse([302, 190, 322, 210], fill='black')
    
    # Nose
    draw.polygon([(256, 220), (246, 260), (266, 260)], fill='#FFD1B3', outline='black')
    
    # Mouth (smile)
    draw.arc([220, 260, 292, 310], 0, 180, fill='black', width=3)
    
    # Save
    img.save(str(avatar_path))
    print(f"✓ Sample avatar created: {avatar_path}")
    print(f"  Resolution: 512x512 pixels")
    print(f"  Replace this with your own avatar image for better results")
    
    return True


def verify_setup():
    """Verify the setup is correct"""
    print("\n" + "="*50)
    print("Avatar Setup Verification")
    print("="*50)
    
    backend_dir = Path(__file__).parent
    checks = {
        "assets directory": backend_dir / "assets",
        "outputs/videos directory": backend_dir / "outputs" / "videos",
        "avatar_face.png": backend_dir / "assets" / "avatar_face.png",
        "avatar_pipeline.py": backend_dir / "ml" / "avatar_pipeline.py",
        "tts_generator.py": backend_dir / "ml" / "tts_generator.py",
        "sadtalker_generator.py": backend_dir / "ml" / "sadtalker_generator.py",
        "wav2lip_processor.py": backend_dir / "ml" / "wav2lip_processor.py",
    }
    
    all_good = True
    for check_name, path in checks.items():
        exists = path.exists()
        status = "✓" if exists else "✗"
        print(f"{status} {check_name}: {path}")
        if not exists:
            all_good = False
    
    print("="*50)
    
    if all_good:
        print("✓ Setup verification passed!")
    else:
        print("✗ Some files are missing")
    
    return all_good


if __name__ == "__main__":
    print("Setting up Avatar Image...")
    
    # Create sample avatar
    if create_sample_avatar():
        # Verify setup
        verify_setup()
        print("\nNext steps:")
        print("1. Review the avatar image at: backend/assets/avatar_face.png")
        print("2. Replace with your own avatar image if desired")
        print("3. Update AVATAR_FACE_PATH in .env if using different image")
        print("4. Run: python -m uvicorn backend.main:app --reload")
        print("5. Test: curl -X POST http://localhost:8000/video/generate")
    else:
        print("\nFailed to create avatar")
        sys.exit(1)
