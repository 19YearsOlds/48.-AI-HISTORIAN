def plausibility(divergence, constraints):
    return max(0, 1 - divergence / constraints)