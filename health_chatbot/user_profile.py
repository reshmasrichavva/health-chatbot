class UserProfile:
    def __init__(self):
        self.age=None;self.smoker=False

class ProfileManager:
    def __init__(self):
        self.profiles={}

    def get_or_create_profile(self,u):
        if u not in self.profiles:
            self.profiles[u]=UserProfile()
        return self.profiles[u]
