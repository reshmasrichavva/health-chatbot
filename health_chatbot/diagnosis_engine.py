class Diagnosis:
    def __init__(self,n,c):
        self.condition=type("obj",(),{"name":n})
        self.confidence=c

class DiagnosisEngine:
    def __init__(self,kb): pass

    def generate_differential(self,d):
        names=[n for n,_ in d]
        res=[]
        if "fever" in names: res.append(Diagnosis("Infection",0.7))
        if "headache" in names: res.append(Diagnosis("Migraine",0.6))
        if "chest_pain" in names: res.append(Diagnosis("Heart Issue",0.9))
        return res