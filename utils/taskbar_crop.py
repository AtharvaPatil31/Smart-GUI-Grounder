from PIL import Image
import os

# Crop bottom ~280 pixels (good for 1080p screens)
TASKBAR_HEIGHT = 280

os.makedirs("outputs", exist_ok=True)


def crop_taskbar(image_path):

    image = Image.open(image_path)

    width, height = image.size

    top = max(0, height - TASKBAR_HEIGHT)

    crop = image.crop((0, top, width, height))

    crop_path = "outputs/taskbar.jpg"

    crop.save(crop_path, quality=80, optimize=False)

    print(f"\nTaskbar Crop Size : {crop.size}")

    return crop_path, top