class Agent:
    def __init__(self, name:str,level:int):
        self.code_name=name
        self.__clearance_level=level
    def report(self):
        print(f"Agent {self.code_name} reporting. clearance level: {self.__clearance_level}")
    def get_clearance_level(self):
        return self.__clearance_level
    def set_clearance_level(self,level):
        if level<1 or level>5:
            raise ValueError("Clearance level must be between 1 and 5")
    