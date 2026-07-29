from dataclasses import dataclass, field
from typing import Any


@dataclass
class ExecutionResult:
    """
    Stores the result of one executed action.
    """

    action: str
    success: bool

    target: str | None = None

    confidence: float = 0.0
    score: float = 0.0

    message: str = ""

    observation: str = ""


class AgentState:
    """
    Shared state between Planner and Executor.

    This object is the agent's memory.
    """

    def __init__(self):

        # -------------------------
        # User Goal
        # -------------------------

        self.goal = ""

        # -------------------------
        # Progress
        # -------------------------

        self.finished = False

        self.step_number = 0

        self.max_steps = 30

        # -------------------------
        # Application Context
        # -------------------------

        self.current_app = "Unknown"

        self.window_title = "Unknown"

        # -------------------------
        # Latest Screen Observation
        # -------------------------

        self.screen_summary = ""

        # -------------------------
        # Action History
        # -------------------------

        self.completed_steps: list[ExecutionResult] = []

        self.failed_steps: list[ExecutionResult] = []

        self.last_result: ExecutionResult | None = None

    # ==========================================================
    # Goal
    # ==========================================================

    def set_goal(self, goal: str):

        self.goal = goal

    # ==========================================================
    # Window Info
    # ==========================================================

    def set_current_app(self, app: str):

        self.current_app = app

    def set_window_title(self, title: str):

        self.window_title = title

    # ==========================================================
    # Screen Observation
    # ==========================================================

    def set_screen_summary(self, summary: str):

        self.screen_summary = summary

    # ==========================================================
    # Results
    # ==========================================================

    def add_result(self, result: ExecutionResult):

        self.last_result = result

        if result.success:

            self.completed_steps.append(result)

        else:

            self.failed_steps.append(result)

        self.step_number += 1

    # ==========================================================
    # Finish
    # ==========================================================

    def mark_finished(self):

        self.finished = True

    # ==========================================================
    # Reset
    # ==========================================================

    def reset(self):

        self.goal = ""

        self.finished = False

        self.step_number = 0

        self.current_app = "Unknown"

        self.window_title = "Unknown"

        self.screen_summary = ""

        self.completed_steps.clear()

        self.failed_steps.clear()

        self.last_result = None

    # ==========================================================
    # Safety
    # ==========================================================

    @property
    def reached_limit(self):

        return self.step_number >= self.max_steps

    # ==========================================================
    # Prompt
    # ==========================================================

    def to_prompt(self):

        if self.completed_steps:

            completed = "\n".join(
                f"- {r.action} ({r.target})"
                if r.target
                else f"- {r.action}"
                for r in self.completed_steps
            )

        else:

            completed = "None"

        if self.failed_steps:

            failed = "\n".join(
                f"- {r.action} ({r.target}) : {r.message}"
                if r.target
                else f"- {r.action} : {r.message}"
                for r in self.failed_steps
            )

        else:

            failed = "None"

        if self.last_result:

            last = (
                f"{self.last_result.action} "
                f"(success={self.last_result.success}, "
                f"score={self.last_result.score:.1f})"
            )

        else:

            last = "None"

        return f"""
GOAL:
{self.goal}

CURRENT APPLICATION:
{self.current_app}

WINDOW TITLE:
{self.window_title}

STEP:
{self.step_number}/{self.max_steps}

LAST RESULT:
{last}

SCREEN OBSERVATION:
{self.screen_summary or "Unknown"}

SUCCESSFUL ACTIONS:
{completed}

FAILED ACTIONS:
{failed}

Think carefully.

If the goal is already complete,
respond with exactly

FINISHED

Otherwise return ONLY ONE next action.
"""

    # ==========================================================
    # Debug
    # ==========================================================

    def __str__(self):

        return (
            "\n========== AGENT STATE ==========\n"
            f"Goal            : {self.goal}\n"
            f"Current App     : {self.current_app}\n"
            f"Window Title    : {self.window_title}\n"
            f"Step            : {self.step_number}/{self.max_steps}\n"
            f"Completed       : {len(self.completed_steps)}\n"
            f"Failed          : {len(self.failed_steps)}\n"
            f"Finished        : {self.finished}\n"
            "=================================\n"
        )