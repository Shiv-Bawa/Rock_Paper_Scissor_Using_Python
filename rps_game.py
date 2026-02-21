import random 

def gameWin(comp, you):
    if comp == you:
        return None
    if comp == "r":
        if you == "p":
            return True
        elif you == "s":
            return False
    if comp == "p":
        if you == "s":
            return True
        elif you == "r":
            return False
    if comp == "s":
        if you == "r":
            return True
        elif you == "p":
            return False



print("Computer Turn: Rock(r), Paper(p) and Scissor(s)?")
randNo = random.randint(1,3)
if randNo == 1:
    comp = "r"
elif randNo == 2:
    comp = "p"
elif randNo == 3:
    comp = "s"
    
you = input("Your Turn: Rock(r), Paper(p) and Scissor(s)? ")


print("Computer's Choice: ", comp)
print("Your Choice :",you)

a = gameWin(comp,you)

if a == None:
    print("The game is tie!")
elif a:
    print("You Win👍")
else: 
    print("You Lose👎")

