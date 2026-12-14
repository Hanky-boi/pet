class Pets:
    def __init__(self, name, hunger_shown, hunger_hidden, joy, budget, pocket=[]):
        self.name = name
        self.hunger_shown = hunger_shown
        self.hunger_hidden = hunger_hidden
        self.joy = joy
        self.budget = budget
        self.pocket = pocket
    def newpet(self, name, hunger_shown, hunger_hidden, joy, budget, pocket=[]):
        x = Pets(self, name, hunger_shown, hunger_hidden, joy, budget, pocket=[])
        return x
    def food(self):
        while True:
            print(Terrence.hunger_shown, Terrence.hunger_hidden, Terrence.budget)
            ask = int(input("buy food 4 ur pet \n 1. Yes \n 2. No \n"))
            if ask==1:
                if self.budget == 0:
                    print("u dont have money :sob:")
                elif self.budget > 0:
                    self.budget -= 10
                    if self.hunger_shown < 100:
                        self.hunger_shown += 20
                        print("food 4 pet :), -10 budget")
                    elif self.hunger_shown > 100:
                        self.hunger_hidden += 10
                        if self.hunger_hidden > 100:
                            print("Your pet died from overfeeding, womp womp")
                            return
            elif ask==2:
                self.hunger_shown -= 10
                print("no food for pet, -10 hunger")
Terrence = Pets("Terrence", 90, 0, 100, 200, [])
Terrence.food()
print(Terrence.hunger_shown, Terrence.hunger_hidden, Terrence.budget)