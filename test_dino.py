from PIL import Image
from groundingdino.util.inference import load_model, load_image, predict, annotate

MODEL_CONFIG = "../GroundingDINO/groundingdino/config/GroundingDINO_SwinT_OGC.py"
MODEL_WEIGHTS = "weights/groundingdino_swint_ogc.pth"

model = load_model(MODEL_CONFIG, MODEL_WEIGHTS)

image_source, image = load_image("outputs/latest.png")

boxes, logits, phrases = predict(
    model=model,
    image=image,
    caption="chrome icon",
    box_threshold=0.25,
    text_threshold=0.25,
)

print(boxes)
print(logits)
print(phrases)

annotated = annotate(
    image_source=image_source,
    boxes=boxes,
    logits=logits,
    phrases=phrases,
)

Image.fromarray(annotated).save("outputs/dino_prediction.png")