import json

from openai import OpenAI

from planner.state import AgentState

from config import (
    OPENROUTER_API_KEY,
    MODEL_NAME,
)


class PlanningAgent:

    def __init__(self):

        self.client = OpenAI(
            base_url="https://openrouter.ai/api/v1",
            api_key=OPENROUTER_API_KEY,
        )

        with open(
            "prompts/next_action.txt",
            "r",
            encoding="utf-8",
        ) as f:

            self.system_prompt = f.read()

    # --------------------------------------------------

    def next_action(self, state: AgentState):

        prompt = state.to_prompt()

        try:

            response = self.client.chat.completions.create(

                model=MODEL_NAME,

                temperature=0,

                messages=[

                    {
                        "role": "system",
                        "content": self.system_prompt,
                    },

                    {
                        "role": "user",
                        "content": prompt,
                    },

                ],
            )

        except Exception as e:

            print("\n==============================")
            print("LLM ERROR")
            print("==============================")
            print(e)

            return {
                "status": "error",
                "message": str(e)
            }

        answer = response.choices[0].message.content.strip()

        print("\n==============================")
        print("RAW LLM RESPONSE")
        print("==============================")
        print(answer)

        # ------------------------------------------
        # Goal Finished
        # ------------------------------------------

        if answer.upper().startswith("FINISHED"):

            return {
                "status": "finished"
            }

        # ------------------------------------------
        # Parse JSON
        # ------------------------------------------

        try:

            action = json.loads(answer)

            action["status"] = "ok"

            return action

        except Exception:

            print("\nInvalid JSON returned by LLM.")

            return {
                "status": "invalid",
                "raw": answer
            }