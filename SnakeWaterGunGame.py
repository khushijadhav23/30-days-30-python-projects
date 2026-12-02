import random
num=random.randint(1,3)
if(num == 1):
    comp ="snake"
elif( num == 2):
    comp ="water"
else:
    comp ="Gun"

you = input(" Enter the value: \n")

#main game fuction created by def
def game(comp,you):
    if comp==you:
        return None
    elif comp == "snake":
        if you == "Gun":
            return True
        if you == "water":
            return False
    elif comp == "water":
        if you == "snake":
            return True
        if you == "Gun":
            return False
    elif comp == "Gun":
        if you =="water":
            return True
        if you =="snake":
            return  False
result=game( comp,you)
print(f"computer choose: {comp}")
print(f" You choose: {you}")

if result == None:
    print("game is tie")
elif result:
    print("you win!!")
else:
    print("you lose")
