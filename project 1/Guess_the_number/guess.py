import random

print("---Welcome to Guess The Random Nummber Game---")
print("I have selected a number between 1 to 100")

number=random.randint(1,100) #genrating random number using this function
attempts = 0  #concepts used - random module,while loop, conditional statement

while True:
    guess=int(input("enter number you guess :"))
    attempts +=1
    if(guess<number):
        print("OPPS To Low ! Try Again")
    elif(guess>number):
        print("OPPS To High ! Try Again")
    else:
        print(f"WOW YOU GOT IT CONGRATULATION the number {number}")
        print(f"the total attemps you take {attempts} ")
        break