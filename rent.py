print("----Welcome to Room Rent Management----")
rent = int(input("Enter total rent you pay:"))
person_stay = int(input("Enter number of person stay:"))
food = int(input("Enter total food you pay:"))
electricity_bill = int(input("Enter total electricity paid:"))
others = int(input("enter anything u paid (eg installed somthing,repaired something):"))
amount_perperson = (food + rent + electricity_bill + others)//person_stay
print(f"Amount per person is {amount_perperson}")
