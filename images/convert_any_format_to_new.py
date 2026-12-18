from pathlib import Path
from PIL import Image

"""
Converting any image format from the current folder
If you want a quick way to grab any image file in the current directory (PNG, WebP, BMP, TIFF, GIF, etc.) 
and convert it, you can loop over common extensions with pathlib
"""

"""
on Linux, home directories are /home/username/Desktop/... rather than username/home/Desktop/...—with pathlib 
you can also use Path.home() / "Desktop" / "image_file.png" if you ever do need the Desktop folder.)

Here every images doesn't matter the format select all and convert to .jpg in the current path
"""

BASE_DIR = Path(__file__).resolve().parent
SUPPORTED_EXTS = {".png", ".jpg", ".jpeg", ".webp", ".bmp", ".tiff", ".gif"}

for img_path in BASE_DIR.iterdir():
    if img_path.suffix.lower() in SUPPORTED_EXTS:
        output_path = img_path.with_suffix(".jpg")
        if output_path == img_path:
            continue  # skip if it's already a .jpg

        with Image.open(img_path) as img:
            if img.mode in ("RGBA", "P", "LA"):
                img = img.convert("RGB")
            img.save(output_path)
            print(f"Converted: {img_path.name} -> {output_path.name}")