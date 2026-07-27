from PIL import Image, ImageDraw


def draw_prediction(image_path, x, y):

    image = Image.open(image_path)

    draw = ImageDraw.Draw(image)

    r = 12

    # Red circle
    draw.ellipse(
        (
            x - r,
            y - r,
            x + r,
            y + r,
        ),
        fill="red",
        outline="white",
        width=3,
    )

    # Crosshair
    draw.line((x - 25, y, x + 25, y), fill="red", width=3)
    draw.line((x, y - 25, x, y + 25), fill="red", width=3)

    # Label
    draw.text((x + 18, y - 30), "Prediction", fill="red")

    output = "outputs/prediction.png"

    image.save(output)

    return output