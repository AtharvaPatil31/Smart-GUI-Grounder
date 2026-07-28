from PIL import Image
from grounding.parser import parse_coordinates
import os

CROP_SIZE = 500


def crop_around_prediction(image_path, x, y):

    image = Image.open(image_path)

    width, height = image.size

    # Create a padded image so the crop is always CROP_SIZE × CROP_SIZE
    padded = Image.new(
        "RGB",
        (width + CROP_SIZE * 2, height + CROP_SIZE * 2),
        (0, 0, 0),
    )

    padded.paste(image, (CROP_SIZE, CROP_SIZE))

    # Shift coordinates because of padding
    x += CROP_SIZE
    y += CROP_SIZE

    left = x - CROP_SIZE // 2
    top = y - CROP_SIZE // 2

    crop = padded.crop(
        (
            left,
            top,
            left + CROP_SIZE,
            top + CROP_SIZE,
        )
    )

    os.makedirs("outputs", exist_ok=True)

    crop_path = "outputs/autofocus_crop.png"

    crop.save(crop_path)

    print(f"Crop Size : {crop.size}")

    # Convert back to original image coordinates
    offset_x = left - CROP_SIZE
    offset_y = top - CROP_SIZE

    return crop_path, offset_x, offset_y


def refine_prediction(
    grounder,
    taskbar_image,
    instruction,
    coarse_result,
):

    coarse_x, coarse_y = parse_coordinates(
        coarse_result,
        taskbar_image
    )

    print("\n==============================")
    print("AUTOFOCUS")
    print("==============================")
    print(f"Coarse Prediction : ({coarse_x}, {coarse_y})")

    crop_path, offset_x, offset_y = crop_around_prediction(
        taskbar_image,
        coarse_x,
        coarse_y
    )

    print(f"Zoom Crop : {crop_path}")

    refined_result = grounder.ground_crop(
        crop_path,
        instruction
    )

    print("\nRefined Model Output:")
    print(refined_result)

    crop_x, crop_y = parse_coordinates(
        refined_result,
        crop_path
    )

    final_x = crop_x + offset_x
    final_y = crop_y + offset_y

    print(f"\nFinal Taskbar Coordinates : ({final_x}, {final_y})")

    return final_x, final_y