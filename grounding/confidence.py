import math


def distance(a, b):
    return math.sqrt(
        (a[0] - b[0]) ** 2 +
        (a[1] - b[1]) ** 2
    )


def estimate_confidence(history):

    """
    history = [
        (stage0_x, stage0_y),
        (stage1_x, stage1_y),
        (stage2_x, stage2_y),
        (stage3_x, stage3_y)
    ]
    """

    if len(history) < 2:
        return "LOW", 40

    # ----------------------------------------
    # Movement between stages
    # ----------------------------------------

    moves = []

    for i in range(1, len(history)):
        moves.append(
            distance(
                history[i - 1],
                history[i]
            )
        )

    avg_move = sum(moves) / len(moves)
    last_move = moves[-1]

    score = 100

    # ----------------------------------------
    # Penalize average movement
    # ----------------------------------------

    if avg_move > 10:
        score -= (avg_move - 10) * 0.8

    # ----------------------------------------
    # Penalize final jump
    # ----------------------------------------

    if last_move > 8:
        score -= (last_move - 8) * 1.2

    # ----------------------------------------
    # Reward convergence
    # ----------------------------------------

    if len(moves) >= 3:

        if moves[2] < moves[1] < moves[0]:
            score += 8

        elif moves[2] < moves[1]:
            score += 5

    # ----------------------------------------
    # Clamp
    # ----------------------------------------

    score = int(max(40, min(100, score)))

    # ----------------------------------------
    # Confidence label
    # ----------------------------------------

    if score >= 90:
        level = "VERY HIGH"

    elif score >= 75:
        level = "HIGH"

    elif score >= 60:
        level = "MEDIUM"

    else:
        level = "LOW"

    return level, score