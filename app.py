from PIL import Image

from screen.screenshot import capture_screenshot
from models.gui_grounder import GUIGrounder
from grounding.autofocus import refine_prediction
from automation.mouse import move_and_click
from utils.draw import draw_prediction
from utils.taskbar_crop import crop_taskbar


def main():

    print("=" * 50)
    print("🚀 Smart GUI Grounder")
    print("=" * 50)

    # Capture Screenshot
    print("\n📸 Taking Screenshot...")
    image = capture_screenshot()

    # Screenshot Size
    img = Image.open(image)
    width, height = img.size

    print(f"📐 Screenshot Size : ({width}, {height})")

    # User Instruction
    instruction = input("\n📝 Instruction: ")

    # Crop Taskbar
    print("\n🖼️ Cropping Taskbar...")
    taskbar_image, offset_y = crop_taskbar(image)

    print(f"Taskbar Image  : {taskbar_image}")
    print(f"Taskbar Offset : {offset_y}")

    # Load Vision Model
    grounder = GUIGrounder()

    print("\n🤖 Running First Pass...")

    first_pass = grounder.ground(
        taskbar_image,
        instruction
    )

    print("\n==============================")
    print("FIRST PASS OUTPUT")
    print("==============================")
    print(first_pass)

    try:

        print("\n🔍 Running Multi-Stage AutoFocus...")

        taskbar_x, taskbar_y, confidence, score = refine_prediction(
            grounder,
            taskbar_image,
            instruction,
            first_pass
        )

        print("\n==============================")
        print("FINAL TASKBAR COORDINATES")
        print("==============================")
        print(f"({taskbar_x}, {taskbar_y})")

        # Convert to desktop coordinates
        screen_x = taskbar_x
        screen_y = taskbar_y + offset_y

        print("\n==============================")
        print("FINAL SCREEN COORDINATES")
        print("==============================")
        print(f"({screen_x}, {screen_y})")

        print("\n==============================")
        print("CONFIDENCE")
        print("==============================")
        print(f"Level : {confidence}")
        print(f"Score : {score}%")

        # Check bounds
        if not (0 <= screen_x < width and 0 <= screen_y < height):
            print("\n❌ Coordinates are outside the screenshot!")
            return

        print("\n🎯 Drawing Prediction...")

        output = draw_prediction(
            image,
            screen_x,
            screen_y
        )

        print("✅ Prediction drawn successfully.")
        print(f"📁 Saved to: {output}")

        # -------------------------------
        # Automatic Mouse Click
        # -------------------------------

        if score >= 95:

            print("\n🤖 High confidence detected.")
            print("🖱 Auto-clicking in 2 seconds...")

            import time
            time.sleep(2)

            move_and_click(
                screen_x,
                screen_y
            )

            print("✅ Click completed!")

        else:

            answer = input(
                f"\nConfidence is {score}%. Click anyway? (y/n): "
            )

            if answer.lower() == "y":

                move_and_click(
                    screen_x,
                    screen_y
                )

                print("✅ Click completed!")

            else:

                print("❌ Click cancelled.")

    except Exception as e:

        print("\n❌ ERROR")
        print(e)


if __name__ == "__main__":
    main()