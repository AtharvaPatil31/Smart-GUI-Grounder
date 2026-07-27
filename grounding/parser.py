import re
from PIL import Image


def parse_coordinates(response, image_path):

    response = response.strip()

    # Extract x, y numbers using regex (handles parentheses, brackets, whitespace, newlines)
    match = re.search(r"(\d+(?:\.\d+)?)\s*,\s*(\d+(?:\.\d+)?)", response)
    if not match:
        raise ValueError(f"Could not parse coordinates from model response:\n{response}")

    x = float(match.group(1))
    y = float(match.group(2))

    image = Image.open(image_path)
    width, height = image.size

    print(f"\nImage Size Used By Parser: {width} x {height}")

    # Case 1: Normalized coordinates in [0, 1] range
    if 0 <= x <= 1.0 and 0 <= y <= 1.0:
        pixel_x = int(round(x * width))
        pixel_y = int(round(y * height))
        print("Detected NORMALIZED coordinates [0..1].")

    # Case 2: Normalized coordinates in [0, 1000] range (standard for Qwen-VL / GUI grounding models)
    elif 0 <= x <= 1000 and 0 <= y <= 1000 and (x > 1.0 or y > 1.0):
        pixel_x = int(round((x / 1000.0) * width))
        pixel_y = int(round((y / 1000.0) * height))
        print("Detected NORMALIZED coordinates [0..1000].")

    # Case 3: Raw pixel coordinates
    else:
        pixel_x = int(round(x))
        pixel_y = int(round(y))
        print("Detected PIXEL coordinates.")

    return pixel_x, pixel_y