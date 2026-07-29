import re

CLICK_WORDS = [
    "click",
    "open",
    "select",
    "choose",
]

DOUBLE_CLICK_WORDS = [
    "double click",
    "double-click",
]

RIGHT_CLICK_WORDS = [
    "right click",
    "right-click",
]

HOVER_WORDS = [
    "hover",
]

SCROLL_DOWN_WORDS = [
    "scroll down",
]

SCROLL_UP_WORDS = [
    "scroll up",
]


def parse_action(instruction):

    original = instruction.strip()
    text = original.lower()

    # ---------------------------------
    # TYPE
    # ---------------------------------

    if text.startswith("type"):

        remainder = original[4:].strip()

        separators = [
            " in ",
            " into ",
            " inside ",
            " on ",
        ]

        lower = remainder.lower()

        for sep in separators:

            if sep in lower:

                idx = lower.index(sep)

                typed_text = remainder[:idx].strip()
                target = remainder[idx + len(sep):].strip()

                typed_text = typed_text.strip('"').strip("'")

                return {
                    "action": "type",
                    "text": typed_text,
                    "target": target,
                }

        remainder = remainder.strip('"').strip("'")

        return {
            "action": "type",
            "text": remainder,
            "target": None,
        }

    # ---------------------------------
    # DOUBLE CLICK
    # ---------------------------------

    for word in DOUBLE_CLICK_WORDS:

        if word in text:

            target = original[len(word):].strip()

            return {
                "action": "double_click",
                "target": target,
            }

    # ---------------------------------
    # RIGHT CLICK
    # ---------------------------------

    for word in RIGHT_CLICK_WORDS:

        if word in text:

            target = original[len(word):].strip()

            return {
                "action": "right_click",
                "target": target,
            }

    # ---------------------------------
    # HOVER
    # ---------------------------------

    for word in HOVER_WORDS:

        if word in text:

            target = original[len(word):].strip()

            return {
                "action": "hover",
                "target": target,
            }

    # ---------------------------------
    # SCROLL DOWN
    # ---------------------------------

    for word in SCROLL_DOWN_WORDS:

        if word in text:

            return {
                "action": "scroll_down",
            }

    # ---------------------------------
    # SCROLL UP
    # ---------------------------------

    for word in SCROLL_UP_WORDS:

        if word in text:

            return {
                "action": "scroll_up",
            }

    # ---------------------------------
    # DEFAULT CLICK
    # ---------------------------------

    target = original

    for word in CLICK_WORDS:
        target = re.sub(rf"\b{word}\b", "", target, flags=re.IGNORECASE)

    target = target.strip()

    return {
        "action": "click",
        "target": target,
    }