import networkx as nx

class CasualGraph:
    def __init__(self):
        self.graph = nx.DiGraph()

    def add_cause(self, cause, effect, strength):
        self.graph.add_edge(cause, effect, weight=stregth)