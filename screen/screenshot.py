import pyautogui
import os

OUTPUT_DIR = "outputs"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "latest.png")


def capture_screenshot():
    """
    Takes a screenshot of the current screen
    and saves it inside outputs/latest.png
    """

    os.makedirs(OUTPUT_DIR, exist_ok=True)

    screenshot = pyautogui.screenshot()

    screenshot.save(OUTPUT_PATH)

    print(f"✅ Screenshot saved at: {OUTPUT_PATH}")

    return OUTPUT_PATH


if __name__ == "__main__":
    capture_screenshot()