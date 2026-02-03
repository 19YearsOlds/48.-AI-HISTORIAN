import random

def battle(a_power, b_power):
    prob = a_power / (a_power + b_power)
    return random.random() < prob