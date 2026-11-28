import random


def next_state(current_state, states, transition_map):
    return random.choices(
        states,
        weights=transition_map[current_state],
        k=1
    )[0]


def step_distribution(distribution, P):
    """Perkalian vektor baris (1xN) dengan matriks (NxN) tanpa NumPy."""
    n = len(distribution)
    return [
        sum(distribution[i] * P[i][j] for i in range(n))
        for j in range(n)
    ]


if __name__ == "__main__":
    random.seed(42)
    states = ["PATROL", "ATTACK", "RETREAT"]
    P = [
        [0.60, 0.35, 0.05],
        [0.20, 0.70, 0.10],
        [0.50, 0.10, 0.40]
    ]
    transition_map = {states[i]: P[i] for i in range(len(states))}

    current = "PATROL"
    print("A. Simulasi Transisi Stokastik (5 Langkah dari PATROL):")
    for step in range(1, 6):
        current = next_state(current, states, transition_map)
        print(f"   Step {step}: {current}")

    dist = [1.0, 0.0, 0.0]
    print(" B. Distribusi Probabilitas State (5 Langkah): ")
    for step in range(1, 6):
        dist = step_distribution(dist, P)
        print(f"   Step {step}: {[round(x, 4) for x in dist]}") 