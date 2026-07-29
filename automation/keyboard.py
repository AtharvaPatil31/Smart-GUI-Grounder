import pyautogui


def type_text(text):

    pyautogui.write(
        text,
        interval=0.02
    )


def press_key(key):

    pyautogui.press(key)


def hotkey(*keys):

    pyautogui.hotkey(*keys)