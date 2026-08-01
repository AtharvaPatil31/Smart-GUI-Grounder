from PIL import Image
import os

os.makedirs("outputs", exist_ok=True)


def crop_desktop(image_path):

    # For desktop, no actual crop needed — just return the original path
    # Avoids re-opening and re-saving the same image (was a no-op copy)

    return image_path