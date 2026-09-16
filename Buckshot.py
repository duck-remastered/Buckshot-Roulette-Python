import time
import random

illegal_names = ["god", "dealer", "satan"]
items_list = ["cigs", "cuffs", "phone", "beer", "magnifying glass", "saw", "meds"]

class Gun:
    def __init__(self):
        self.bullet_order = []
        self.number_live = 0
        self.number_blank = 0
        self.total_bullets = self.number_live + self.number_blank
        self.live_shot = 0
        self.blank_shot = 0
        self.saw_active = False
        self.current_bullet = ""

    def load(self):
       self.number_live = random.randint(1,4)
       self.number_blank = random.randint(1,4)
       self.bullet_order = ["live"] * self.number_live + ["blank"] * self.number_blank
       random.shuffle(self.bullet_order)
       self.current_bullet = self.bullet_order.pop(0)
       print('load complete')

    def activate_saw(self):
        self.saw_active = True
        print("Saw activated.")

    def beer(self):
        print(self.bullet_order)
        beer_bullet = self.current_bullet
        self.current_bullet = self.bullet_order.pop(0)
        print(f"Current bullet ejected. It was {beer_bullet}.")

    def glass(self):
        print("Shhh..")
        time.sleep(1)
        print(self.current_bullet)
        print(f"The current bullet is {self.current_bullet}.")

    def phone(self):
        if len(self.bullet_order) < 2:
            print("Too bad")
        else:
            randomBullet = random.randint(0, self.total_bullets)
            print(f"Bullet number {randomBullet} is {self.bullet_order[randomBullet]}.")

class Player:
    name: str
    def __init__(self):
        self.name = str()
        self.health = 5
        self.items = []
        self.action_choice = ""
        self.cuffed = False
        if self.name.lower != "dealer":
            self.opponent = "Dealer"
        else:
           self.opponent = "You"

    def set_name(self,name):
       self.name = name

    def damage(self, amount):
       self.health += amount
    def heal(self, amount):
       self.health += amount

    def get_items(self):
        for i in range(3):
            self.items.append(items_list[random.randint(0,6)])
        print(self.items)
            

    def use_item(self):
        gun = Gun()
        dealer = Player()
        item_choice = input("Which items would you like to use? ").lower()
        if item_choice in self.items:
            print(f"You used {item_choice}.")
            if item_choice == "cigs":
                if self.health == 5:
                    print("Max health already achieved.")
                    time.sleep(1)
                else:
                    self.health += 1
                    print("1 health gained.")
            if item_choice == "cuffs":
                print('player cuffs works')
                dealer.get_cuffed()
                print("Dealer handcuffed.")
            if item_choice == "phone":
                print('player phone works')
                gun.phone()
            if item_choice == "beer":
                print('player beer works')
                gun.beer()
            if item_choice == "magnifying glass":
                print('player glass works')
                gun.glass()
            if item_choice == "saw":
                print('player saw works')
                gun.activate_saw()
            if item_choice == "meds":
                medsLuck = random.randint(1,10)
                if medsLuck >= 4:
                    self.damage(1)
                    print("Unlucky. Took one damage from expired meds.")
                elif medsLuck < 4:
                    if self.health == 5:
                        print("Max health already achieved.")
                        time.sleep(1)
                    else:
                        self.health += 1
                        print("1 health gained.")
            self.items.remove(item_choice)
        else:
           print("You don't have that item")

    def get_cuffed(self):
        self.cuffed = True

#work in progress
class Dealer_wip:
    name: str
    def __init__(self):
        self.name = str()
        self.health = 5
        self.items = []
        self.action_choice = ""
        self.cuffed = False
        if self.name.lower != "dealer":
            self.opponent = "Dealer"
        else:
           self.opponent = "You"

    def set_name(self,name):
       self.name = name

    def damage(self, amount):
       self.health += amount
    def heal(self, amount):
       self.health += amount

    def get_items(self):
        for i in range(3):
            self.items.append(items_list[random.randint(0,6)])
        print(self.items)
            

    def use_item(self):
        gun = Gun()
        dealer = Player()
        item_choice = input("Which items would you like to use? ").lower()
        if item_choice in self.items:
            print(f"You used {item_choice}.")
            if item_choice == "cigs":
                if self.health == 5:
                    print("Max health already achieved.")
                    time.sleep(1)
                else:
                    self.health += 1
                    print("1 health gained.")
            if item_choice == "cuffs":
                print('player cuffs works')
                dealer.get_cuffed()
                print("Dealer handcuffed.")
            if item_choice == "phone":
                print('player phone works')
                gun.phone()
            if item_choice == "beer":
                print('player beer works')
                gun.beer()
            if item_choice == "magnifying glass":
                print('player glass works')
                gun.glass()
            if item_choice == "saw":
                print('player saw works')
                gun.activate_saw()
            if item_choice == "meds":
                medsLuck = random.randint(1,10)
                if medsLuck >= 4:
                    self.damage(1)
                    print("Unlucky. Took one damage from expired meds.")
                elif medsLuck < 4:
                    if self.health == 5:
                        print("Max health already achieved.")
                        time.sleep(1)
                    else:
                        self.health += 1
                        print("1 health gained.")
            self.items.remove(item_choice)
        else:
           print("You don't have that item")

    def get_cuffed(self):
        self.cuffed = True

class Game:
    def __init__(self):
        player = Player()
        player.set_name("You")
        dealer = Player()
        dealer.set_name("Dealer")
        gun = Gun()
        self.round = 1
        self.turn = "player"
        self.level = 1
        self.playing = True

game = Game()
gun = Gun()
player = Player()

print("Welcome to Buckshot Roulette in Python!")
time.sleep(0.25)
print("Created by Duck Remastered")
time.sleep(0.25)
print("STILL WIP!!!")
time.sleep(0.25)
print("PLAY THE ACTUAL GAME FIRST!!!")
time.sleep(2)
start = input("Press enter to begin")
if len(start)>=0:
  print("Dealer: Please sign the waiver to continue.")
while True:
  player.name = input("Sign the waiver with your name here: ")
  for illegalName in illegal_names:
    if illegalName in player.name:
      print("Illegal name. Try again.")
      continue
  if len(player.name) < 1:
    print("Please give a name")
  else:
    break

#testing items
gun.load()
player.get_items()
player.use_item()
