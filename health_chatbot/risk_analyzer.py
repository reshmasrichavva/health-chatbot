from enum import Enum

class RiskLevel(Enum):
    LOW=1;MEDIUM=2;HIGH=3

class Risk:
    def __init__(self,l,s,a):
        self.level=l;self.score=s;self.recommended_action=a

class RiskAnalyzer:
    def __init__(self,kb): pass

    def analyze(self,d,t,p,tr,u):
        score=len(d)*30
        if score>60: return Risk(RiskLevel.HIGH,score,"Doctor needed")
        elif score>30: return Risk(RiskLevel.MEDIUM,score,"Monitor")
        else: return Risk(RiskLevel.LOW,score,"Rest")