def clamp(value):
    return max(0.0, min(1.0, value))


def low_health(hp):
    return clamp((50 - hp) / 30)


def medium_health(hp):
    return max(0.0, 1.0 - abs(hp - 50) / 30)


def high_health(hp):
    return clamp((hp - 50) / 30)


def enemy_near(distance):
    return clamp((10 - distance) / 8)


def fuzzy_decision(hp, distance):
    low = low_health(hp)
    medium = medium_health(hp)
    high = high_health(hp)
    near = enemy_near(distance)

    scores = {
        "RETREAT": min(low, near),
        "DEFEND": min(medium, near),
        "ATTACK": min(high, near)
    }

    if max(scores.values()) == 0:
        return "PATROL", scores

    priority = {
        "RETREAT": 3,
        "DEFEND": 2,
        "ATTACK": 1
    }

    best_action = max(scores, key = lambda a: (scores[a], priority[a]))
    return best_action, scores


if __name__ == "__main__":
    action, scores = fuzzy_decision(hp = 35, distance = 4)
    print("Input       : HP = 35, Distance = 4m")
    print("Fuzzy Scores:", {k: round(v, 2) for k, v in scores.items()})
    print("Keputusan   :", action)