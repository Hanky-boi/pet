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
        feed_counter = 0
        while True:
            print(Terrence.hunger_shown, Terrence.hunger_hidden, Terrence.budget)
            #print(Eoin.hunger_shown, Eoin.hunger_hidden, Eoin.budget)
            ask = int(input(f"buy food 4 ur {self.name} \n 1. Yes \n 2. No \n"))
            if self.hunger_shown < 0 or self.hunger_shown == 0:
                print(f"ur {self.name} starved u monster, they ate {feed_counter} times")
                return
            if ask==1:
                if self.budget == 9 or self.budget < 9:
                    print("u dont have money :sob:")
                elif self.budget > 10:
                    self.budget -= 10
                    feed_counter += 1
                    if self.hunger_shown < 100:
                        self.hunger_shown += 20
                        print(f"food 4 {self.name} :), -10 budget")
                    elif self.hunger_shown == 100 or self.hunger_shown > 100:
                        self.hunger_hidden += 10
                        if self.hunger_hidden == 100:
                            print(f"Your {self.name} died from overfeeding, womp womp, they ate {feed_counter} times")
                            return
            elif ask==2:
                if self.hunger_hidden > 0:
                    self.hunger_hidden -= 10
                    print(f"no food for {self.name}, but they have saturation IV")
                elif self.hunger_hidden < 0 or self.hunger_hidden == 0:
                    self.hunger_shown -= 10
                    print(f"no food for {self.name}, -10 hunger")
    def play(self):
        while True:
            ask = int(input(f"how do u wanna play w ur {self.name}? \n 1. fetch \n 2. go on a walk \n 3. teach a trick"))
            if ask == 1:
Terrence = Pets("Terrence", 50, 0, 100, 200, [])
Eoin = Pets("owen", 200, 90, 0, 2, [])
#Eoin.food()
Terrence.food()