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

    def _run_model(self, image_path, instruction, crop=False):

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

        if crop:

            user_prompt = f"""
The image is a ZOOMED-IN crop.

The requested object is guaranteed to be inside this crop.

Your task is ONLY to refine the previous prediction.

Target:
{instruction}

IMPORTANT:
- Do NOT search outside this crop.
- Think carefully.
- Return the CENTER of the object.
- Coordinates must be NORMALIZED from 0 to 1000 relative to THIS crop ONLY.

Output:

x,y

No explanations.
No markdown.
No extra text.
"""

        else:

            user_prompt = f"""
User instruction:

{instruction}

IMPORTANT:

1. Carefully inspect the image.
2. Find the requested UI element.
3. Think carefully before answering.
4. Coordinates MUST be NORMALIZED from 0 to 1000.
5. (0,0) is the TOP-LEFT of THIS IMAGE.
6. (1000,1000) is the BOTTOM-RIGHT of THIS IMAGE.
7. Return the CENTER of the requested object.

Output:

x,y

Example:

532,812

No explanations.
No markdown.
No extra text.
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
        return self._run_model(
            image_path=image_path,
            instruction=instruction,
            crop=False,
        )

    def ground_crop(self, image_path, instruction):
        return self._run_model(
            image_path=image_path,
            instruction=instruction,
            crop=True,
        )