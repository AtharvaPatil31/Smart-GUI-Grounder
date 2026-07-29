import time

from automation.mouse import (
    move_and_click,
    move_and_double_click,
    move_and_right_click,
    move_only,
)

from automation.keyboard import (
    type_text,
    press_key,
    hotkey,
)

from automation.scroll import (
    scroll,
    scroll_up,
    scroll_down,
)

from automation.wait import wait


def perform_action(action, **kwargs):

    action = action.lower()

    if action == "click":

        move_and_click(
            kwargs["x"],
            kwargs["y"]
        )

        time.sleep(kwargs.get("wait", 0.4))

    elif action == "double_click":

        move_and_double_click(
            kwargs["x"],
            kwargs["y"]
        )

        time.sleep(kwargs.get("wait", 0.6))

    elif action == "right_click":

        move_and_right_click(
            kwargs["x"],
            kwargs["y"]
        )

        time.sleep(kwargs.get("wait", 0.4))

    elif action == "hover":

        move_only(
            kwargs["x"],
            kwargs["y"]
        )

    elif action == "type":

        type_text(
            kwargs["text"]
        )

    elif action == "press":

        press_key(
            kwargs["key"]
        )

    elif action == "hotkey":

        hotkey(
            *kwargs["keys"]
        )

    elif action == "scroll":

        scroll(
            kwargs["amount"]
        )

    elif action == "scroll_up":

        scroll_up()

    elif action == "scroll_down":

        scroll_down()

    elif action == "wait":

        wait(
            kwargs["seconds"]
        )

    else:

        raise ValueError(
            f"Unknown action: {action}"
        )