import random

choices = ["rock","paper","scissors"]

user=input("enter your choice (rock/paper/scissors) :")
computer=random.choice(choices)

print(f"Your pick : {user}")
print(f"Computer pick : {computer}")

if user == computer:
    print("Its Tie!")
elif user == rock:
    if computer == paper:
        print("WOW Computer Win")
    else:
        print("You Lose!!")
elif user == paper:
    if computer == scissors:
        print("WOW Computer Win")
    else:
        print("You Lose!!")
elif user == scissors:
    if computer == rock:
        print("WOW Computer Win")
    else:
        print("You Lose!!")
else:
    print("Invalid choice")