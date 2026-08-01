import json
import time

from openai import OpenAI, RateLimitError

from planner.state import AgentState

from config import (
    OPENROUTER_API_KEY,
    GEMINI_API_KEY,
    MODEL_NAME,
)


class PlanningAgent:

    def __init__(self):

        api_key = GEMINI_API_KEY or OPENROUTER_API_KEY
        base_url = (
            "https://generativelanguage.googleapis.com/v1beta/openai/"
            if GEMINI_API_KEY
            else "https://openrouter.ai/api/v1"
        )
        self.client = OpenAI(
            base_url=base_url,
            api_key=api_key,
        )

        with open(
            "prompts/next_action.txt",
            "r",
            encoding="utf-8",
        ) as f:

            self._system_prompt = f.read()

    # --------------------------------------------------

    def next_action(self, state: AgentState):

        prompt = state.to_prompt()

        max_retries = 3
        for attempt in range(max_retries):
            try:
                response = self.client.chat.completions.create(
                    model=MODEL_NAME,
                    temperature=0,
                    max_tokens=150,
                    messages=[
                        {
                            "role": "system",
                            "content": self._system_prompt,
                        },
                        {
                            "role": "user",
                            "content": prompt,
                        },
                    ],
                )
                break
            except Exception as e:
                is_rate_limit = "429" in str(e) or isinstance(e, RateLimitError) or "RESOURCE_EXHAUSTED" in str(e)
                if is_rate_limit and attempt < max_retries - 1:
                    wait_sec = 10
                    print(f"\n⚠️ Rate limit hit. Waiting {wait_sec}s... (Attempt {attempt + 1}/{max_retries})")
                    time.sleep(wait_sec)
                else:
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