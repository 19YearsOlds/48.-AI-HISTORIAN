def intervene(state, variable, delta):
    state[variable] = state.get(variable, 0) + delta