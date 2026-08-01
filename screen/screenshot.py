import pyautogui
import os

OUTPUT_DIR = "outputs"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "latest.jpg")

# Create output directory once at import time
os.makedirs(OUTPUT_DIR, exist_ok=True)


def capture_screenshot():
    """
    Takes a screenshot of the current screen
    and saves it as JPEG for much faster encoding/smaller file size.
    """

    screenshot = pyautogui.screenshot()

    screenshot.save(OUTPUT_PATH, quality=80, optimize=False)

    print(f"✅ Screenshot saved at: {OUTPUT_PATH}")

    return OUTPUT_PATH


if __name__ == "__main__":
    capture_screenshot()