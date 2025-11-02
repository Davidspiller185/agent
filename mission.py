from Agent import Agent
class Mission:
    def __init__(self, name:str,location:str,agent):
        self.mission_name=name
        self.location=location
        self.assigned_agent=agent
    def brief(self):
      print(f"mission name: {self.mission_name} Target: {self.location} Agent: {self.assigned_agent.code_name}")

