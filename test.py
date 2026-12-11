class Hero:
    def __init__(self, name, money, inventory=[]):
        self.name = name
        self.money = money
        self.inventory = inventory
        self.attack = 15
    def buy(self, item):
        self.inventory.append(item)
        print(self.inventory)
    def potion(self):
         self.hp += 10
    def attack(self, goblin):
         goblin.HP -= self.attack
def create_hero(name, money, inventory):
     x = Hero(name, money, inventory)
     return x
#create new instance
Athena = Hero("Athena", 500, ["child", "child2"])
Athena.buy("another Child")
Leo = ("Leo", 0, ["Sword"])