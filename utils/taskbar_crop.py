from PIL import Image
import os


def crop_taskbar(image_path):

    image = Image.open(image_path)

    width, height = image.size

    # Bottom 18% of the screen
    top = int(height * 0.82)

    crop = image.crop((0, top, width, height))

    os.makedirs("outputs", exist_ok=True)

    crop_path = "outputs/taskbar.png"

    crop.save(crop_path)

    return crop_path, top