from PIL import Image
import os

# Crop bottom ~280 pixels (good for 1080p screens)
TASKBAR_HEIGHT = 280


def crop_taskbar(image_path):

    image = Image.open(image_path)

    width, height = image.size

    top = max(0, height - TASKBAR_HEIGHT)

    crop = image.crop((0, top, width, height))

    os.makedirs("outputs", exist_ok=True)

    crop_path = "outputs/taskbar.png"

    crop.save(crop_path)

    print(f"\nTaskbar Crop Size : {crop.size}")

    return crop_path, top