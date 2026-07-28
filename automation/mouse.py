import pyautogui


pyautogui.FAILSAFE = True
pyautogui.PAUSE = 0.2


def move_mouse(x, y):

    print(f"\n🖱 Moving mouse to ({x}, {y})")

    pyautogui.moveTo(
        x,
        y,
        duration=0.3
    )


def click_mouse():

    print("🖱 Clicking...")

    pyautogui.click()


def move_and_click(x, y):

    move_mouse(x, y)
    click_mouse()