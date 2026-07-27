from screen.screenshot import capture_screenshot
from models.gui_grounder import GUIGrounder
from grounding.parser import parse_coordinates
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

    # Show screenshot size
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

    print("\n🤖 Searching inside taskbar...")

    result = grounder.ground(taskbar_image, instruction)

    print("\n==============================")
    print("RAW MODEL RESPONSE")
    print("==============================")
    print(result)

    try:

        x, y = parse_coordinates(
    result,
    taskbar_image
)

        print(f"\n📍 Crop Coordinates : ({x}, {y})")

        final_x = x
        final_y = y + offset_y

        print(f"📍 Screen Coordinates : ({final_x}, {final_y})")

        width, height = img.size

        if not (0 <= final_x < width and 0 <= final_y < height):
            print("\n❌ Coordinates are OUTSIDE the screenshot!")
            print(f"Image Size : ({width}, {height})")
            return

        print("\n🎯 Drawing prediction...")

        output = draw_prediction(
            image,
            final_x,
            final_y
        )

        print("✅ Draw function executed.")
        print(f"📁 Saved to: {output}")

    except Exception as e:

        print("\n❌ Error")
        print(e)


if __name__ == "__main__":
    main()