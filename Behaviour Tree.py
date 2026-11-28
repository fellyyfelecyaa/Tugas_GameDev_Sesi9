class Status:
    SUCCESS = "SUCCESS"
    FAILURE = "FAILURE"
    RUNNING = "RUNNING"


class ConditionNode:
    def __init__(self, condition):
        self.condition = condition

    def tick(self, state):
        return Status.SUCCESS if self.condition(state) else Status.FAILURE


class ActionNode:
    def __init__(self, name, action_fn):
        self.name = name
        self.action_fn = action_fn

    def tick(self, state):
        status = self.action_fn(state)
        print(f"  [BT] Task '{self.name}' -> {status}")
        return status


class Sequence:
    """Menjalankan child berurutan; berhenti jika ada FAILURE atau RUNNING."""
    def __init__(self, children):
        self.children = children

    def tick(self, state):
        for child in self.children:
            status = child.tick(state)
            if status != Status.SUCCESS:
                return status
        return Status.SUCCESS


class Selector:
    """Mencoba alternatif berurutan hingga salah satu SUCCESS atau RUNNING."""
    def __init__(self, children):
        self.children = children

    def tick(self, state):
        for child in self.children:
            status = child.tick(state)
            if status != Status.FAILURE:
                return status
        return Status.FAILURE


def build_behaviour_tree():
    def do_retreat(state):
        state["distance"] += 5
        return Status.SUCCESS

    def do_reload(state):
        state["ammo"] = 10
        return Status.RUNNING

    def do_attack(state):
        state["ammo"] -= 1
        return Status.SUCCESS

    def do_patrol(state):
        return Status.RUNNING

    retreat_seq = Sequence([
        ConditionNode(lambda s: s["hp"] < 30),
        ActionNode("RETREAT", do_retreat)
    ])

    reload_seq = Sequence([
        ConditionNode(lambda s: s["distance"] < 10 and s["ammo"] == 0),
        ActionNode("RELOAD", do_reload)
    ])

    attack_seq = Sequence([
        ConditionNode(lambda s: s["distance"] < 10 and s["ammo"] > 0),
        ActionNode("ATTACK", do_attack)
    ])

    patrol_act = ActionNode("PATROL", do_patrol)

    return Selector([retreat_seq, reload_seq, attack_seq, patrol_act])


if __name__ == "__main__":
    bt_root = build_behaviour_tree()
    npc_state = {"hp": 70, "ammo": 0, "distance": 5}
    print("State Awal  :", npc_state)
    status = bt_root.tick(npc_state)
    print("Status Root :", status)
    print("State Akhir :", npc_state)