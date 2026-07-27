import json


def parse_bbox(response):

    response = response.strip()

    # Remove markdown if present
    response = response.replace("```json", "")
    response = response.replace("```", "")

    data = json.loads(response)

    return (
        int(data["x1"]),
        int(data["y1"]),
        int(data["x2"]),
        int(data["y2"])
    )