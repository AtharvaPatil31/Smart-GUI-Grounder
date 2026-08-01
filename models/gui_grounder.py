import time
from openai import OpenAI, RateLimitError
from PIL import Image
import base64
import io

from config import OPENROUTER_API_KEY, GEMINI_API_KEY, MODEL_NAME


class GUIGrounder:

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
            timeout=30,
        )

        # Cache system prompt — read once, not on every API call
        with open("prompts/grounding.txt", "r", encoding="utf-8") as f:
            self._system_prompt = f.read()

    def encode_image(self, image_path):
        """Encode image to base64, resizing if too large to reduce API latency."""

        img = Image.open(image_path)
        w, h = img.size

        # Downscale large screenshots — VLM doesn't need 1920x1080 full res
        # 1280px max is plenty for GUI element detection
        MAX_DIM = 1280
        if w > MAX_DIM or h > MAX_DIM:
            scale = MAX_DIM / max(w, h)
            new_w = int(w * scale)
            new_h = int(h * scale)
            img = img.resize((new_w, new_h), Image.LANCZOS)

        # Encode as JPEG in memory (no disk I/O)
        buffer = io.BytesIO()
        img.save(buffer, format="JPEG", quality=75)
        return base64.b64encode(buffer.getvalue()).decode("utf-8"), img.size

    def _run_model(self, image_path, instruction, crop=False):

        image_base64, img_size = self.encode_image(image_path)

        print(f"\n📸 Grounding: '{instruction}' | Image: {img_size} | Crop: {crop}")

        if crop:

            user_prompt = f"""The image is a ZOOMED-IN crop.
Target: {instruction}
Return the CENTER of the object.
Coordinates: NORMALIZED 0-1000 relative to THIS crop.
Output: x,y
No explanations. No markdown."""

        else:

            user_prompt = f"""Find: {instruction}
Coordinates: NORMALIZED 0-1000. (0,0)=top-left, (1000,1000)=bottom-right.
Return CENTER of the object.
Output: x,y
No explanations. No markdown."""

        max_retries = 3
        for attempt in range(max_retries):
            try:
                response = self.client.chat.completions.create(
                    model=MODEL_NAME,
                    temperature=0,
                    max_tokens=20,
                    messages=[
                        {
                            "role": "system",
                            "content": self._system_prompt,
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
                                        "url": f"data:image/jpeg;base64,{image_base64}"
                                    },
                                },
                            ],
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
                    print(f"\n❌ VLM REQUEST FAILED: {type(e).__name__}: {e}")
                    raise

        content = response.choices[0].message.content.strip()

        print(f"📍 Model response: {content}")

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