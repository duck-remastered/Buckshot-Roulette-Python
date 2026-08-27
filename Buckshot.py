#imports
import time
import random

#initialize vars
itemsList = ["Cigs","Cuffs","Phone","Beer","Magnifying Glass","Saw","Meds"]
itemsCurrent = []
itemsCurrentDealer = []
gameRound = 1
totalBullets = 0
numberLive = 0
numberBlank = 0
liveShot = 0
blankShot = 0
dealerHealth = 5
playerHealth = 5
turn = "player"
actionChoicePlayer = "Attack"
sawActive = False
cuffsPlayerActive = False
cuffsDealerActive = False
orderBullets = []
currentBullet = ""
gameLevel = 1

def loadBullets():
  global totalBullets, numberLive, numberBlank, orderBullets, currentBullet
  numberLive = random.randint(1, 4)
  numberBlank = random.randint(1, 4)
  totalBullets = numberLive + numberBlank
  orderBullets = ["live"] * numberLive + ["blank"] * numberBlank
  random.shuffle(orderBullets)
  currentBullet = orderBullets.pop(0)
  print("There are " , numberLive , " live shells and " , numberBlank , " blanks.")
  print("Dealer: I load the bullets in a random order")
  print(currentBullet)

def itemGrab():
   itemsThisRound = 0
   while itemsThisRound < 3:
     itemInHand = random.choice(itemsList)
     itemChoice = input(f"Take {itemInHand}? ")
     if itemChoice.lower() == "y" or itemChoice.lower() == "yes":
       itemsCurrent.append(itemInHand)
       itemsThisRound += 1
     else:
       itemsThisRound = itemsThisRound
   print(itemsCurrent)
  #dealer item grab
   for i in range(3): 
    itemsCurrentDealer.append(random.choice(itemsList))
    
def roundStart():
  loadBullets()
  if gameLevel>1:
    itemGrab()

def itemsUse():
  global cuffsDealerActive, sawActive, actionChoicePlayer, currentBullet
  print("The items you have are " , itemsCurrent , ".")
  itemUseChoice = input("Which item would you like to use? ")
  if itemUseChoice in itemsCurrent:
    print("You use " , itemUseChoice)
    if itemUseChoice == "Cigs":
      if playerHealth == 5:
        print("Max health already achieved.")
        itemsCurrent.append("cigs")
        print("It's ok you get the cigs back im not mean :)")
        time.sleep(1)
        print("Dealer has " , dealerHealth , "health.\nPlayer has " , playerHealth , "health.")
      else:
        playerHealth += 1
        print("1 health gained.")
        print("Dealer has " , dealerHealth , "health.\nPlayer has " , playerHealth , "health.")
    if itemUseChoice == "Cuffs":
      cuffsDealerActive = True
      print("Dealer handcuffed.")
    if itemUseChoice == "Phone":
      randomBullet = random.randint(1,totalBullets)
      print("Bullet number " , randomBullet , "is " , orderBullets[randomBullet] , ".")
    if itemUseChoice == "Beer":
      print("Current bullet ejected. It was" , currentBullet , ".")
      currentBullet = orderBullets.pop(0)
    if itemUseChoice == "Magnifying Glass":
      print("The current bullet is" , currentBullet , ".")
    if itemUseChoice == "Saw":
      sawActive = True
      print("Saw activated.")
    if itemUseChoice == "Meds":
      medsLuck = random.randint(1,10)
      if medsLuck >= 4:
        playerHealth -= 1
        print("Unlucky. Took one damage from expired meds.")
      elif medsLuck < 4:
        if playerHealth == 5:
          print("Max health already achieved.")
          itemsCurrent.append("meds")
          print("It's ok you get the meds back im not mean :)")
          time.sleep(1)
          print("Dealer has " , dealerHealth , "health.\nPlayer has " , playerHealth , "health.")
        else:
          playerHealth += 1
          print("Lucky. Gain one health.")
          print("Dealer has " , dealerHealth , "health.\nPlayer has " , playerHealth , "health.")
    itemsCurrent.remove(itemUseChoice)  
  elif itemUseChoice in itemsList:
    print("You don't have that item.")
    actionChoicePlayer = input("What would you like to do? 'Use item' or 'Attack' ")
  else:
    print("That's not an item.")
    actionChoicePlayer = input("What would you like to do? 'Use item' or 'Attack' ")

def shoot(shootAt):
  global orderBullets, currentBullet, turn, playerHealth, dealerHealth, numberBlank, numberLive
  if shootAt == "player":
    if turn == "player":
      print("Shooting yourself.")
    else:
      print("Dealer shooting you.")
    if currentBullet == "blank":
      numberBlank -= 1
      time.sleep(1)
      print("Click!")
      print("Blank.")
      print("Dealer has " , dealerHealth , "health.\nPlayer has " , playerHealth , "health.")
      turn = "player"
      mainGameLoop()
    elif currentBullet == "live":
       numberLive -= 1
       time.sleep(1)
       print("Bang!")
       print("Live.")
       if sawActive == True:
         playerHealth -= 2
         print("Saw active. You took two damage")
         print("Dealer has " , dealerHealth , "health.\nPlayer has " , playerHealth , "health.")
       else:
         playerHealth -= 1
         print("You took one damage.")
         print("Dealer has " , dealerHealth , "health.\nPlayer has " , playerHealth , "health.")
       if turn == "dealer":
         turn = "player"
       else:
         turn = "dealer"
  if shootAt == "dealer":
    if turn == "player":
      print("Shooting dealer.")
    else:
      print("Dealer shooting itself.")
    if currentBullet == "blank":
      numberBlank -= 1
      time.sleep(1)
      print("Click")
      print("Blank.")
      print("Dealer has " , dealerHealth , "health.\nPlayer has " , playerHealth , "health.")
      turn = "dealer"
      mainGameLoop()
    elif currentBullet == "live":
      numberLive -= 1
      time.sleep(1)
      print("Bang!")
      print("Live.")
      if sawActive == True:
        dealerHealth -= 2
        print("Saw active. Dealer took two damage")
        print("Dealer has " , dealerHealth , "health.\nPlayer has " , playerHealth , "health.")
      else:
        dealerHealth -= 1
        print("Dealer took one damage.")
        print("Dealer has " , dealerHealth , "health.\nPlayer has " , playerHealth , "health.")
      if turn == "dealer":
         turn = "player"
      else:
         turn = "dealer"
      mainGameLoop()

def attack():
  fireChoice = input("Who would you like to attack? 'Player' or 'Dealer' ")
  if fireChoice.lower() == "player":
    shoot("player")
  elif fireChoice.lower() == "dealer":
    shoot("dealer")
  else:
    print("That is not a valid option")
    attack()

def mainGameLoop():
  global totalBullets, numberBlank, numberLive, actionChoicePlayer, gameLevel, playerHealth, dealerHealth
  totalBullets = numberBlank + numberLive
  time.sleep(1)
  if playerHealth < 1:
    print("YOU DIED")
    return
  if dealerHealth < 1:
    if gameLevel == 1:
      print("Dealer: So, you think you can win this, huh?")
      time.sleep(1)
      print("Dealer: Well, you can't. We're playing by my rules here, so we're going again.")
      gameLevel = 2
    elif gameLevel == 2:
      print("Dealer: Wow, you did it again.")
      time.sleep(1)
      print("Dealer: Let's play one more round to see who's the boss.")
      gameLevel = 3
    elif gameLevel == 3:
      print("Dealer: ...")
      time.sleep(1)
      print("YOU WIN!!!")
      time.sleep(1)
      if playerHealth > 5:
        print("Cheater. You don't deserve this win.")
      elif playerHealth == 5:
        print("Damn. You absolutely cooked the dealer.")
      elif playerHealth >= 3:
          print("Could've been better, but also could've been worse.")
      elif playerHealth == 1:
        print("That was close, but you won.")
      else:
        print("How did you get that health.")
      return
    playerHealth = 5
    dealerHealth = 5
    print("Dealer has " , dealerHealth , "health.\nPlayer has " , playerHealth , "health.")
    roundStart()
  if totalBullets < 1:
    roundStart()
  if turn == "player":
    print("Player turn")
    time.sleep(0.25)
    print("Dealer has " , dealerHealth , "health.\nPlayer has " , playerHealth , "health.")
    time.sleep(0.25)
    if itemsCurrent == []:
      print("You have no items")
    else:
        print("The items you have are " , itemsCurrent)
    time.sleep(0.25)
    if itemsCurrentDealer == []:
      print("Dealer has no items")
    else:
      print("The items the dealer has are " , itemsCurrentDealer)
    time.sleep(0.25)
    while True:
        actionChoicePlayer = input("What would you like to do? 'Use item' or 'Attack' ")
        if actionChoicePlayer.lower() == "use item":
          itemsUse()
          break
        elif actionChoicePlayer.lower() == "attack":
          attack()
          break
        elif actionChoicePlayer.lower() == "quit":
          if dealerHealth < 1 and gameLevel > 2:
            print("I would say you ragequit but you beat the game so congrats I guess")
          else:
            print("Haha you ragequit lol")
          quit()
        else:
          print("Invalid action")
  #Dealer AI time let's go
  elif turn == "dealer":
    print("Dealer turn")
    global liveShot, blankShot
    chanceLive = (numberLive - liveShot) / totalBullets
    if chanceLive >= 0.45:
      shoot("player")
    else:
      shoot("dealer")
  mainGameLoop()
      

# Game start and setup name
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
  name = input("Sign the waiver with your name here: ")
  if name == "":
    print("Please give a name")
  else:
    break
print("Dealer: Hello ", name)
time.sleep(1)
print("Dealer: Let's begin")
#Clears screen and resets cursor position to top left
print("\033[H\033[J", end="")
mainGameLoop()
