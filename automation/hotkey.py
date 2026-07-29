import keyboard


HOTKEY = "ctrl+shift+g"


def wait_for_hotkey():

    print(">>> Waiting for hotkey")

    keyboard.wait(HOTKEY)

    print(">>> Hotkey pressed")

    keyboard.clear_all_hotkeys()   # optional

    print(">>> Returning")