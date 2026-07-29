from planner.state import AgentState
from planner.agent import PlanningAgent
from planner.executor import Executor


class AgentLoop:

    def __init__(self, grounder):

        self.state = AgentState()

        self.agent = PlanningAgent()

        self.executor = Executor(grounder)

    # ----------------------------------------------------

    def run(self, goal: str):

        self.state.reset()

        self.state.set_goal(goal)

        print(self.state)

        while (
            not self.state.finished
            and not self.state.reached_limit
        ):

            print("\n===================================")
            print("STEP", self.state.step_number + 1)
            print("===================================")

            # ----------------------------------------
            # Ask Planner
            # ----------------------------------------

            action = self.agent.next_action(
                self.state
            )

            status = action.get("status")

            # ----------------------------------------
            # Goal Complete
            # ----------------------------------------

            if status == "finished":

                print("\n✅ Goal Completed.")

                self.state.mark_finished()

                break

            # ----------------------------------------
            # LLM Error
            # ----------------------------------------

            if status == "error":

                print("\n❌ LLM Error")

                print(action["message"])

                break

            # ----------------------------------------
            # Invalid JSON
            # ----------------------------------------

            if status == "invalid":

                print("\n❌ Invalid JSON from LLM")

                print(action["raw"])

                break

            # ----------------------------------------
            # Execute
            # ----------------------------------------

            result = self.executor.execute(action)

            # ----------------------------------------
            # Store Result
            # ----------------------------------------

            self.state.add_result(result)

            print()

            print(result)

            print(self.state)

        # -------------------------------------------------

        if self.state.reached_limit:

            print()

            print("Maximum steps reached.")

        print()

        print("========== FINAL STATE ==========")

        print(self.state)