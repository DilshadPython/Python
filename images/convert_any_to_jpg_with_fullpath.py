from pathlib import Path
from PIL import Image

# Directory where this .py file is located
BASE_DIR = Path(__file__).resolve().parent

input_file = BASE_DIR / "one.png"
# this is change it as it is written
output_file = input_file.with_suffix(".jpg")  # automatically changes extension

with Image.open(input_file) as img:
    # Convert to RGB if saving as JPEG to avoid transparency errors
    if output_file.suffix.lower() in {".jpg", ".jpeg"} and img.mode in ("RGBA", "P"):
        img = img.convert("RGB")
    img.save(output_file)