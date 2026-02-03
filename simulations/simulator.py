from warfare.strategy import escalation_risk

class Simulator:
    def step(self, state):
        state.global_tension += escalation_risk(state.global_tension) * 0.01