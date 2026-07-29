from ui.popup import ask_instruction
from automation.hotkey import wait_for_hotkey

from models.gui_grounder import GUIGrounder
from planner.loop import AgentLoop


def process_command():

    print("=" * 50)
    print("🚀 Smart GUI Grounder")
    print("=" * 50)

    # -----------------------------------
    # Ask User Instruction
    # -----------------------------------

    instruction = ask_instruction()

    if not instruction:
        print("❌ No instruction entered.")
        return

    instruction = instruction.strip()

    if instruction == "":
        print("❌ Empty instruction.")
        return

    # -----------------------------------
    # Run the Autonomous Agent Loop
    # -----------------------------------

    grounder = GUIGrounder()

    loop = AgentLoop(grounder)

    loop.run(instruction)


def main():

    print("=" * 60)
    print("🚀 Smart GUI Grounder is Running")
    print("Press Ctrl + Shift + G anytime")
    print("=" * 60)

    while True:

        wait_for_hotkey()

        process_command()

        print("\n--------------------------------")
        print("✅ Ready for next command...")
        print("--------------------------------\n")


if __name__ == "__main__":
    main()