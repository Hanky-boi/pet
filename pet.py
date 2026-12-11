class Pets:
    def __init__(self, name, hunger, joy, budget, pocket=[]):
        self.name = name
        self.hunger = hunger
        self.joy = joy
        self.budget = budget
        self.pocket = pocket
    def food(self):
        ask = input("buy food 4 ur pet \n 1. Yes \n 2. No \n")
        if ask==1:
            self.budget =- 10
            self.hunger += 20
            return
        elif ask==2:
            self.hunger =- 10
            print("no food for pet, -10 hunger")
            return
    def newpet(name, budget, pocket):
        x = Pets(name, budget, pocket)
        return x
Terrence = Pets("Terrence", 100, 100, 100, [])
Terrence.food()
print(Terrence.hunger)