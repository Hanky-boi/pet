import os
os.system('cls' if os.name == 'nt' else 'clear')
import random
import time
reset = 0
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
    def system(self):
        feed = 1
        play = 3
        job = 3
        feed_counter = 0
        while True:
            while feed == 1:
                rand = random.randint(1, 500)
                if rand == 1:
                    print(f"your {self.name} randomly found uranium on the carpet and ate it, it died boohoo")
                    print("game over")
                    print("heres your pet's stats :")
                    print(f"name = {self.name} \nhunger = {self.hunger_shown} \nhappiness = {self.joy} \nmoney = {self.budget} \nwhats in their pocket = {self.pocket}")
                    return
                print(Terrence.joy, Terrence.hunger_shown, Terrence.hunger_hidden, Terrence.budget)
                    #print(Eoin.joy, Eoin.hunger_shown, Eoin.hunger_hidden, Eoin.budget)
                ask = int(input(f"buy food 4 ur {self.name} \n 1. Yes \n 2. No \n 3. Play time \n"))
                if self.hunger_shown < 0 or self.hunger_shown == 0:
                        print(f"ur {self.name} starved u monster, they ate {feed_counter} times")
                        return
                if ask==1:
                        if self.budget == 9 or self.budget < 9:
                            print("u dont have money :sob:")
                        elif self.budget > 10 or self.budget==10:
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
                elif ask==3:
                        feed = 3
                        play = 1
                elif ask==4:
                     feed = 3
                     job == 1
            while play == 1:
                rand = random.randint(1, 500)
                if rand == 1:
                    print(f"your {self.name} randomly found uranium on the carpet and ate it, it died boohoo")
                    print("game over")
                    print("heres your pet's stats :")
                    print(f"name = {self.name} \nhunger = {self.hunger_shown} \nhappiness = {self.joy} \nmoney = {self.budget} \nwhats in their pocket = {self.pocket}")
                    return
                print(Terrence.joy, Terrence.hunger_shown, Terrence.hunger_hidden, Terrence.budget)
                #print(Eoin.joy, Eoin.hunger_shown, Eoin.hunger_hidden, Eoin.budget)
                if self.hunger_shown < 0 or self.hunger_shown == 0:
                        print(f"ur {self.name} starved u monster, they ate {feed_counter} times")
                        return
                ask = int(input(f"how do u wanna play w ur {self.name}? \n 1. fetch \n 2. go on a walk \n 3. teach a trick \n"))
                number = random.randint(1, 100)
                if self.joy > 99:
                    print(f"ur {self.name} is tired, try something else")
                    self.joy = 100
                    feed = 1
                    play = 3
                elif self.joy < 100:
                    if ask == 1:
                        if number > 25:
                            print(f"ur {self.name} had a fun time, +5 happiness")
                            self.joy += 5
                            if self.hunger_hidden > 0:
                                self.hunger_hidden -= 5
                            elif self.hunger_hidden == 0 or self.hunger_hidden < 0:
                                self.hunger_shown -= 5
                        elif number < 25:
                            print(f"your {self.name} didnt like playing, -10 happiness")
                            self.joy -= 10
                            if self.hunger_hidden > 0:
                                self.hunger_hidden -= 5
                            elif self.hunger_hidden == 0 or self.hunger_hidden < 0:
                                self.hunger_shown -= 5
                        elif number == 25:
                            print(f"ur {self.name} got ran over by a truck, they died :sob:")
                            print("game over")
                            print("heres your pet's stats :")
                            print(f"name = {self.name} \nhunger = {self.hunger_shown} \nhappiness = {self.joy} \nmoney = {self.budget} \nwhats in their pocket = {self.pocket}")
                            return
                    elif ask == 2:
                        if number > 10:
                            print(f"ur {self.name} loved the walk, +3 happiness")
                            self.joy += 3
                            if self.hunger_hidden > 0:
                                self.hunger_hidden -= 5
                            elif self.hunger_hidden == 0 or self.hunger_hidden < 0:
                                self.hunger_shown -= 5
                        elif number < 10:
                            print(f"ur {self.name} had a ok time, no gained happiness")
                            if self.hunger_hidden > 0:
                                self.hunger_hidden -= 5
                            elif self.hunger_hidden == 0 or self.hunger_hidden < 0:
                                self.hunger_shown -= 5
                        elif number == 10:
                            print(f"ur {self.name} had a stroke and died :rip:")
                            print("game over")
                            print("heres your pet's stats :")
                            print(f"name = {self.name} \nhunger = {self.hunger_shown} \nhappiness = {self.joy} \nmoney = {self.budget} \nwhats in their pocket = {self.pocket}")
                            return
                    elif ask == 4:
                            feed = 1
                            play = 3
Terrence = Pets("Terrence", 50, 0, 50, 200, [])
Eoin = Pets("owen", 200, 90, 0, 2, [])
#Eoin.system()
Terrence.system()