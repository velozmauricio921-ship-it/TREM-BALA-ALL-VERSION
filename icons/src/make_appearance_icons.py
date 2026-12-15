# Builds the dark and tinted Home Screen icons from icons/AppIcon1024.png.
# Run: python3 icons/src/make_appearance_icons.py (needs Pillow).
import os
from PIL import Image, ImageEnhance, ImageOps

HERE = os.path.dirname(os.path.abspath(__file__))
ICONS = os.path.dirname(HERE)

source = Image.open(os.path.join(ICONS, "AppIcon1024.png")).convert("RGB")
if source.size != (1024, 1024):
    source = source.resize((1024, 1024), Image.Resampling.LANCZOS)

ImageEnhance.Brightness(source).enhance(0.72).save(
    os.path.join(ICONS, "AppIcon1024-dark.png"))
ImageOps.grayscale(source).save(os.path.join(ICONS, "AppIcon1024-tinted.png"))

