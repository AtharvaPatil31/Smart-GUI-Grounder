from openai import OpenAI
from PIL import Image
import base64

from config import OPENROUTER_API_KEY, MODEL_NAME


class GUIGrounder:

    def __init__(self):
        self.client = OpenAI(
            base_url="https://openrouter.ai/api/v1",
            api_key=OPENROUTER_API_KEY,
        )

    def encode_image(self, image_path):
        with open(image_path, "rb") as image:
            return base64.b64encode(image.read()).decode("utf-8")

    def _run_model(self, image_path, instruction):

        img = Image.open(image_path)

        print("\n" + "=" * 60)
        print("IMAGE SENT TO MODEL")
        print("=" * 60)
        print("Path :", image_path)
        print("Size :", img.size)
        print("Instruction :", instruction)
        print("=" * 60)

        image_base64 = self.encode_image(image_path)

        with open("prompts/grounding.txt", "r", encoding="utf-8") as f:
            system_prompt = f.read()

        user_prompt = f"""
User instruction:

{instruction}

IMPORTANT:

1. Carefully inspect the image.
2. Find the requested UI element.
3. Think carefully before answering.
4. Coordinates MUST be in 0-1000 normalized scale (where 0,0 is top-left and 1000,1000 is bottom-right of THIS image).
5. Never use the original desktop resolution.
6. Return the CENTER of the icon.

Return ONLY:

x,y

Example:

142,380
"""

        response = self.client.chat.completions.create(

            model=MODEL_NAME,

            temperature=0,

            messages=[
                {
                    "role": "system",
                    "content": system_prompt,
                },
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "text",
                            "text": user_prompt,
                        },
                        {
                            "type": "image_url",
                            "image_url": {
                                "url": f"data:image/png;base64,{image_base64}"
                            },
                        },
                    ],
                },
            ],
        )

        content = response.choices[0].message.content.strip()

        print("\n==============================")
        print("RAW MODEL RESPONSE")
        print("==============================")
        print(content)

        return content

    def ground(self, image_path, instruction):
        return self._run_model(image_path, instruction)

    def ground_crop(self, image_path, instruction):
        return self._run_model(image_path, instruction)