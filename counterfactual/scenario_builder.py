def build(base_state, change):
    scenario = base_state.copy()
    scenario.update(change)
    return scenario