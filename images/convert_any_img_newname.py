"""
Using pathlib (Recommended for Linux & reliability)
A common catch with relative paths is that Python looks in your current working directory 
(where your terminal is when you run python script.py), which might be different from the folder where 
the script itself lives.
"""
from pathlib import Path
from PIL import Image

# Directory where this .py file is located
BASE_DIR = Path(__file__).resolve().parent

input_file = BASE_DIR / "img_format.png"
output_file = input_file.with_suffix(".jpg")  # automatically changes extension

with Image.open(input_file) as img:
    # Convert to RGB if saving as JPEG to avoid transparency errors
    if output_file.suffix.lower() in {".jpg", ".jpeg"} and img.mode in ("RGBA", "P"):
        img = img.convert("RGB")
    img.save(output_file)