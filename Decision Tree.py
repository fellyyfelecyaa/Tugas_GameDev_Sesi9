class Action:
    def __init__(self, action):
        self.action = action

    def make_decision(self, state):
        return self.action


class Decision:
    def __init__(self, condition, true_node, false_node):
        self.condition = condition
        self.true_node = true_node
        self.false_node = false_node

    def make_decision(self, state):
        if self.condition(state):
            return self.true_node.make_decision(state)
        return self.false_node.make_decision(state)


def build_decision_tree():
    attack = Action("ATTACK")
    retreat = Action("RETREAT")
    reload_ammo = Action("RELOAD")
    patrol = Action("PATROL")

    ammo_decision = Decision(
        condition=lambda s: s["ammo"] > 0,
        true_node=attack,
        false_node=reload_ammo
    )

    distance_decision = Decision(
        condition=lambda s: s["distance"] < 10,
        true_node=ammo_decision,
        false_node=patrol
    )

    root = Decision(
        condition=lambda s: s["hp"] < 30,
        true_node=retreat,
        false_node=distance_decision
    )
    return root


if __name__ == "__main__":
    dt_root = build_decision_tree()
    npc_state = {"hp": 70, "ammo": 15, "distance": 5}
    print("Input State :", npc_state)
    print("Keputusan   :", dt_root.make_decision(npc_state))