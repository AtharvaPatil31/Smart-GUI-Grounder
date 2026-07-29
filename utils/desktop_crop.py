from PIL import Image
import os


def crop_desktop(image_path):

    image = Image.open(image_path)

    os.makedirs("outputs", exist_ok=True)

    output = "outputs/desktop.png"

    image.save(output)

    return output