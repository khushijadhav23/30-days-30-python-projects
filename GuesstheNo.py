import random
computer=random.randrange(1,10)
#randrange is used to define a range for a computer to choose a random number
user = int(input("Enter the Number: \n"))

if(computer > user):
    print(f"computer Numbrer is {computer} ")
    print("Your Guess Number is Low")
elif(user > computer):
    print(f"computer Numbrer is {computer} ")
    print("Your Guess Number is High")
elif(computer == user):
    print("You Win!!!")
else:
    print("enter the valid input")
