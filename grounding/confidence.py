import math


def distance(a, b):
    return math.sqrt(
        (a[0] - b[0]) ** 2 +
        (a[1] - b[1]) ** 2
    )


def estimate_confidence(history):

    if len(history) < 2:
        return "UNKNOWN", 0

    distances = []

    for i in range(len(history) - 1):
        distances.append(
            distance(
                history[i],
                history[i + 1]
            )
        )

    max_jump = max(distances)

    if max_jump < 8:
        return "HIGH", 98

    elif max_jump < 20:
        return "MEDIUM", 85

    else:
        return "LOW", 55