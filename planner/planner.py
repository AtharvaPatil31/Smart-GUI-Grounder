from grounding.action_parser import parse_action
import re

def create_plan(instruction: str):

    """
    Converts one user instruction into a list of executable steps.

    Supports:

    Open Chrome
    Search YouTube
    Click Login
    Type Hello
    Press Enter
    """

    plan = []

    lines = re.split(
    r"\n| then | and then | after that | afterwards |,| and ",
    instruction,
    flags=re.IGNORECASE
)

    for line in lines:

        line = line.strip()

        if not line:
            continue

        parsed = parse_action(line)

        action = parsed["action"]

        # --------------------------
        # SEARCH
        # --------------------------

        if line.lower().startswith("search "):

            query = line[7:].strip()

            plan.append({
                "action": "click",
                "target": "search bar"
            })

            plan.append({
                "action": "type",
                "text": query,
                "target": "search bar"
            })

            plan.append({
                "action": "press",
                "key": "enter"
            })

            continue

        # --------------------------
        # TYPE
        # --------------------------

        if action == "type":

            if parsed.get("target"):

                plan.append({
                    "action": "click",
                    "target": parsed["target"]
                })

            plan.append({
                "action": "type",
                "text": parsed["text"]
            })

            continue

        # --------------------------
        # NORMAL ACTION
        # --------------------------

        plan.append(parsed)

    return plan