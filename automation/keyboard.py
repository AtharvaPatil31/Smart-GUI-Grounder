import pyautogui
import pyperclip


def type_text(text):
    """
    Types text using clipboard paste (Ctrl+V).
    This is far more reliable than pyautogui.write() because:
    - It supports ALL characters (Unicode, special symbols, etc.)
    - It's instant instead of typing one key at a time
    - It works even when keyboard layout is non-English
    """

    old_clipboard = pyperclip.paste()

    try:

        pyperclip.copy(text)

        pyautogui.hotkey("ctrl", "v")

    finally:

        # Restore old clipboard after a small delay
        pyautogui.sleep(0.1)

        pyperclip.copy(old_clipboard)


def press_key(key):

    pyautogui.press(key)


def hotkey(*keys):

    pyautogui.hotkey(*keys)