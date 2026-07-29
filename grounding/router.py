TASKBAR_APPS = [
    "chrome",
    "edge",
    "whatsapp",
    "spotify",
    "notion",
    "windows",
    "start"
]


def should_use_taskbar(instruction):

    instruction = instruction.lower()

    for app in TASKBAR_APPS:
        if app in instruction:
            return True

    return False