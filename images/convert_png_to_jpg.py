from PIL import Image

# If the image is in the exact same folder where you are running your Python script, you can just pass the filename:
img = Image.open("one.png")

# (Note: Adding .convert("RGB") is important when saving PNG to JPG in Pillow, because PNGs often have an 
# alpha/transparency channel (RGBA) that JPEG does not support—without it, Pillow usually raises an OSError.)
img.convert("RGB").save("two.jpg")



