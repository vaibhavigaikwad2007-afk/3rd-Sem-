# menu store karna hai 
menu = {'Pizza':120,'Pasta':80,'Cold Coffee':60,'Burger':80}

print("Welcome to your Cafe")
print("Our Menu\nPizza = 120Rs\nPasta = 80Rs\nCold Coffee = 60Rs\nBurger = 80Rs")
order_amount=0

item_1 = input("enter what you want:") #input see value item me store ki

if item_1 in menu:
    order_amount=order_amount+menu[item_1]
    print(f"your item {item_1} is added sucessfully")
else:
    print("item you selected is not in your menu")

another_order=input("Anything else you want to order(Yes/No)")

if another_order == "Yes":
    item_2 = input("enter what you want")
    if item_2 in menu:
        order_amount=order_amount+menu[item_2]
        print(f"your item{item_2} is added sucessfully")
    else:
        print("item you selected is not in your menu")

print(f"Your total ordered bill is {order_amount}")