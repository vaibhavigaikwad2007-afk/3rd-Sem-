#Online Food Ordring System
class Restaurant:
    def __init__(self,name):
        self.name = name
    def select_restaurant(self):
        print("name of restaurant:",self.name)

class Food(Restaurant):
    def __init__(self,name,food):
        super().__init__(name)
        self.food = food 
    def display_food(self):
        print("Food:",self.food)

class Customer(Food):
    def __init__(self,name,food,yourname,address,number):
        super().__init__(name,food)
        self.yourname = yourname 
        self.address = address
        self.number = number
    def display_details(self):
        print("enter details Yourname, Address, Number",self.yourname,self.address,self.number)

class Order(Customer):
    def __init__(self,name,food,yourname,address,number,bill):
        super().__init__(name,food,yourname,address,number)
        self.bill = bill
    def display_bill(self):
        print("Food price:",self.bill)
        print("Delivery fee: 100")
        print("Total Bill",self.bill+100)
#inputs from user
name = input("Enter restaurant name: ")
food = input("Enter food you want: ")
yourname = input("Enter your name: ")
address = input("Enter your address: ")
number = int(input("Enter your phone number: "))
bill = float(input("Enter food price: "))
#calling
c1 = Order(name,food,yourname,address,number,bill)
c1.select_restaurant()
c1.display_food()
c1.display_details()
c1.display_bill()



