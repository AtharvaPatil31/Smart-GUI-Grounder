from screen.screenshot import capture_screenshot
from models.gui_grounder import GUIGrounder
from grounding.autofocus import refine_prediction
from utils.draw import draw_prediction
from utils.taskbar_crop import crop_taskbar
from PIL import Image


def main():

    print("=" * 50)
    print("🚀 Smart GUI Grounder")
    print("=" * 50)

    # Capture Screenshot
    print("\n📸 Taking Screenshot...")
    image = capture_screenshot()

    # Screenshot Size
    img = Image.open(image)
    print(f"📐 Screenshot Size: {img.size}")

    # User Instruction
    instruction = input("\n📝 Instruction: ")

    # Crop Taskbar
    print("\n🖼️ Cropping Taskbar...")
    taskbar_image, offset_y = crop_taskbar(image)

    print(f"Taskbar image : {taskbar_image}")
    print(f"Taskbar offset: {offset_y}")

    # Load Vision Model
    grounder = GUIGrounder()

    print("\n🤖 Running First Pass...")

    result = grounder.ground(
        taskbar_image,
        instruction
    )

    print("\n==============================")
    print("FIRST PASS OUTPUT")
    print("==============================")
    print(result)

    try:

        print("\n🔍 Running AutoFocus...")

        x, y = refine_prediction(
            grounder,
            taskbar_image,
            instruction,
            result
        )

        print(f"\n📍 Refined Taskbar Coordinates : ({x}, {y})")

        # Convert to full screen coordinates
        final_x = x
        final_y = y + offset_y

        print(f"📍 Final Screen Coordinates : ({final_x}, {final_y})")

        width, height = img.size

        if not (0 <= final_x < width and 0 <= final_y < height):
            print("\n❌ Coordinates are OUTSIDE the screenshot!")
            print(f"Image Size : ({width}, {height})")
            return

        print("\n🎯 Drawing Prediction...")

        output = draw_prediction(
            image,
            final_x,
            final_y
        )

        print("✅ Prediction drawn successfully.")
        print(f"📁 Saved to: {output}")

    except Exception as e:

        print("\n❌ Error")
        print(e)


if __name__ == "__main__":
    main()