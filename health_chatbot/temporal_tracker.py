class TemporalTracker:
    def __init__(self):
        self.history={}

    def record_symptoms(self,u,s,t):
        if u not in self.history: self.history[u]=[]
        self.history[u]+=s