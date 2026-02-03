def narrate(events):
    return " → ".join(e.description for e in events)