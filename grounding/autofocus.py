from PIL import Image
from grounding.parser import parse_coordinates
from grounding.confidence import estimate_confidence
import os

# Single refinement stage — one crop is enough for accurate grounding
# while being 3x faster than the old 3-stage pipeline.
CROP_LEVELS = [
    300,
]

os.makedirs("outputs", exist_ok=True)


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

    crop_path = "outputs/autofocus_crop.jpg"

    crop.save(crop_path, quality=80, optimize=False)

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
    print("AUTOFOCUS REFINEMENT")
    print("==============================")
    print(f"Initial Prediction : ({x}, {y})")

    for stage, crop_size in enumerate(CROP_LEVELS, start=1):

        print(f"\n--- Stage {stage} (crop {crop_size}px) ---")

        crop_path, crop_left, crop_top = crop_around_prediction(
            taskbar_image,
            x,
            y,
            crop_size
        )

        refined_result = grounder.ground_crop(
            crop_path,
            instruction
        )

        crop_x, crop_y = parse_coordinates(
            refined_result,
            crop_path
        )

        # Convert back to original taskbar coordinates
        x = crop_left + crop_x
        y = crop_top + crop_y

        history.append((x, y))

        print(f"Updated Prediction : ({x}, {y})")

    print(f"\n✅ Final Prediction: ({x}, {y})")

    # Estimate confidence
    level, score = estimate_confidence(history)

    print(f"Confidence: {level} ({score}%)")

    return x, y, level, score