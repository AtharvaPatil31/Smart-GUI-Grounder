from PIL import Image
from grounding.parser import parse_coordinates
from grounding.confidence import estimate_confidence
import os

# Multi-stage crop sizes
CROP_LEVELS = [
    500,
    250,
    120,
]


def crop_around_prediction(image_path, x, y, crop_size):

    image = Image.open(image_path)

    width, height = image.size

    half = crop_size // 2

    left = x - half
    top = y - half

    # Keep crop completely inside image
    if left < 0:
        left = 0

    if top < 0:
        top = 0

    if left + crop_size > width:
        left = max(0, width - crop_size)

    if top + crop_size > height:
        top = max(0, height - crop_size)

    right = left + crop_size
    bottom = top + crop_size

    crop = image.crop(
        (
            left,
            top,
            right,
            bottom,
        )
    )

    os.makedirs("outputs", exist_ok=True)

    crop_path = "outputs/autofocus_crop.png"

    crop.save(crop_path)

    print(f"Crop Size : {crop.size}")

    return crop_path, left, top


def refine_prediction(
    grounder,
    taskbar_image,
    instruction,
    coarse_result,
):

    # First prediction from taskbar
    x, y = parse_coordinates(
        coarse_result,
        taskbar_image
    )

    history = [(x, y)]

    print("\n==============================")
    print("MULTI-STAGE AUTOFOCUS")
    print("==============================")
    print(f"Initial Prediction : ({x}, {y})")

    for stage, crop_size in enumerate(CROP_LEVELS, start=1):

        print("\n--------------------------------")
        print(f"Stage {stage}")
        print(f"Crop Size : {crop_size}")
        print("--------------------------------")

        crop_path, crop_left, crop_top = crop_around_prediction(
            taskbar_image,
            x,
            y,
            crop_size
        )

        print(f"Crop Saved : {crop_path}")

        refined_result = grounder.ground_crop(
            crop_path,
            instruction
        )

        print(f"\nStage {stage} Model Output:")
        print(refined_result)

        crop_x, crop_y = parse_coordinates(
            refined_result,
            crop_path
        )

        # Convert back to original taskbar coordinates
        x = crop_left + crop_x
        y = crop_top + crop_y

        history.append((x, y))

        print(f"Updated Prediction : ({x}, {y})")

    print("\n==============================")
    print("FINAL REFINED PREDICTION")
    print("==============================")
    print(f"({x}, {y})")

    # Estimate confidence
    level, score = estimate_confidence(history)

    print("\n==============================")
    print("CONFIDENCE")
    print("==============================")
    print(f"Level : {level}")
    print(f"Score : {score}%")

    return x, y, level, score