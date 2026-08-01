import pyautogui


pyautogui.FAILSAFE = True
pyautogui.PAUSE = 0.05


def move_mouse(x, y):

    print(f"\n🖱 Moving mouse to ({x}, {y})")

    pyautogui.moveTo(
        x,
        y,
        duration=0.1
    )


def click_mouse():

    print("🖱 Clicking...")

    pyautogui.click()


def double_click_mouse():

    print("🖱 Double Clicking...")

    pyautogui.doubleClick()


def right_click_mouse():

    print("🖱 Right Clicking...")

    pyautogui.rightClick()


def move_only(x, y):

    move_mouse(x, y)


def move_and_click(x, y):

    move_mouse(x, y)
    click_mouse()


def move_and_double_click(x, y):

    move_mouse(x, y)
    double_click_mouse()


def move_and_right_click(x, y):

    move_mouse(x, y)
    right_click_mouse()