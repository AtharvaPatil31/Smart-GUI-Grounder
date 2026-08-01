import time

from PIL import Image

from planner.state import ExecutionResult

from screen.screenshot import capture_screenshot
from grounding.router import should_use_taskbar

from utils.desktop_crop import crop_desktop
from utils.taskbar_crop import crop_taskbar
from utils.draw import draw_prediction

from grounding.autofocus import refine_prediction

from automation.actions import perform_action


MAX_RETRIES = 2
MIN_ACCEPT_SCORE = 50




class Executor:

    def __init__(self, grounder):

        self.grounder = grounder

    def execute(self, parsed):

        action = parsed["action"]
        target = parsed.get("target")

        confidence = "UNKNOWN"
        score = 0

        # ------------------------
        # Keyboard Only
        # ------------------------

        if action == "press":

            perform_action(
                action="press",
                key=parsed["key"]
            )

            return ExecutionResult(
                action=action,
                target=target,
                success=True,
                confidence=100,
                score=100,
                message="Key pressed"
            )

        if action == "hotkey":

            perform_action(
                action="hotkey",
                keys=parsed["keys"]
            )

            return ExecutionResult(
                action=action,
                target=target,
                success=True,
                confidence=100,
                score=100,
                message="Hotkey pressed"
            )

        if action == "scroll_up":

            perform_action(action="scroll_up")

            return ExecutionResult(
                action=action,
                target=target,
                success=True,
                confidence=100,
                score=100,
                message="Scrolled up"
            )

        if action == "scroll_down":

            perform_action(action="scroll_down")

            return ExecutionResult(
                action=action,
                target=target,
                success=True,
                confidence=100,
                score=100,
                message="Scrolled down"
            )

        if action == "type" and target is None:

            perform_action(
                action="type",
                text=parsed["text"]
            )

            return ExecutionResult(
                action=action,
                target=None,
                success=True,
                confidence=100,
                score=100,
                message="Typed text"
            )

        # ------------------------
        # Screenshot
        # ------------------------

        time.sleep(0.15)

        image = capture_screenshot()

        img = Image.open(image)

        width, height = img.size

        if should_use_taskbar(target or ""):

            working_image, offset = crop_taskbar(image)

        else:

            working_image = crop_desktop(image)

            offset = 0

        # ------------------------
        # Retry Grounding
        # ------------------------

        for attempt in range(MAX_RETRIES):

            print(f"\nAttempt {attempt + 1}")

            first = self.grounder.ground(
                working_image,
                target
            )

            x, y, confidence, score = refine_prediction(
                self.grounder,
                working_image,
                target,
                first
            )

            if score >= MIN_ACCEPT_SCORE:
                break

            image = capture_screenshot()

            if should_use_taskbar(target or ""):

                working_image, offset = crop_taskbar(image)

            else:

                working_image = crop_desktop(image)

                offset = 0

        if score < MIN_ACCEPT_SCORE:

            print("Prediction failed.")

            return ExecutionResult(
                action=action,
                target=target,
                success=False,
                confidence=confidence,
                score=score,
                message="Prediction failed"
            )

        screen_x = x
        screen_y = y + offset

        draw_prediction(
            image,
            screen_x,
            screen_y
        )

        # ------------------------
        # Execute
        # ------------------------

        if action == "type":

            perform_action(
                action="click",
                x=screen_x,
                y=screen_y
            )

            perform_action(
                action="wait",
                seconds=0.5
            )

            perform_action(
                action="type",
                text=parsed["text"]
            )

        else:

            perform_action(
                action=action,
                x=screen_x,
                y=screen_y
            )

        return ExecutionResult(
            action=action,
            target=target,
            success=True,
            confidence=confidence,
            score=score,
            message="Executed successfully"
        )