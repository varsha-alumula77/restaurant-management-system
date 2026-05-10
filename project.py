class Customer:
    def __init__(self,name,mobile_num):
        self.name=name
        self.mobile_num=mobile_num
class Restaurant:
    def __init__(self,name,menu):
        self.name=name
        self.menu=menu
    def show_menu(self):
        print(self.menu)
class Cart:
    def __init__(self,restaurant,customer):
        self.restaurant=restaurant
        self.customer=customer
        self.items=[]
    def add_items(self,new_item):
        self.items.append(new_item)
    def calculate_cost(self):
        total=0
        for obj in self.items:
            for val in obj.values():
                total+=val
        return total
    def show_bill(self):
        print(self.calculate_cost(),"total bill")
from abc import ABC,abstractmethod
class Payment(ABC):
    @abstractmethod
    def pay(self):
        pass
class Phone_pay(Payment):
    def pay(self,money):
        print(money,"paid via phone pay")
class google_pay(Payment):
    def pay(self,money):
        print(money,"paid via google pay")
print("hello sir/madam welcome to the restaurant")
name=input("enter the name")
mobile_num=input("enter the mobile number")
customer=Customer(name,mobile_num)
print("1.akshaya\n2.ruchis\n3.modern\n4.palleturi_vantalu")
choose_res=input("choose the resturant ")
if choose_res=='1':

    restaurant=Restaurant("1.akshaya",{'1.chicken briyani':399,'2.mutton briyani':689,'3.fish briyani':897,'4.vegtable briyani':299})
    restaurant.show_menu()
    cart=Cart(restaurant,customer)
    while (True):
        item=input("choose the item 1 or 2 or 3 or 4 or done to complete")
        if item=='1':
            cart.add_items({'chicken briyani':399})
        elif item=='2':
            cart.add_items({'mutton briyani':689})
        elif item=='3':
            cart.add_items({'fish briyani':897})
        elif item=='4':
            cart.add_items({'vegtable briyani':299})
        else :
            print("choose item from menu only")
        if (item=="done"):
            break
    cart.show_bill()
    amount=cart.calculate_cost()
    payment_option=input("1.google pay 2.phone_pay")
    if (payment_option=='1'):
        payment=google_pay()
        payment.pay(amount)
    else:
        payment=Phone_pay()
        payment.pay(amount)
elif choose_res=='2':
    restaurant=Restaurant("2.ruchis",{'1.special_cb':399,'2.spicy_mb':689,'3.fish fry':897,'4.pure vb':299})
    restaurant.show_menu()
    cart=Cart(restaurant,customer)
    while (True):
        item=input("choose the item 1 or 2 or 3 or 4 or done to complete")
        if item=='1':
            cart.add_items({'special_cb':399})
        elif item=='2':
            cart.add_items({'spicy_mb':689})
        elif item=='3':
            cart.add_items({'fish fry':897})
        elif item=='4':
            cart.add_items({' pure vb':299})
        else :
            print("choose item from menu only")
        if (item=="done"):
            break
    cart.show_bill()
    amount=cart.calculate_cost()
    payment_option=input("1.google pay 2.phone_pay")
    if (payment_option=='1'):
        payment=google_pay()
        payment.pay(amount)
    else:
        payment=Phone_pay()
        payment.pay(amount)

elif choose_res=='3':
    restaurant=Restaurant("3.modern",{'1.noodles':399,'2.manchuria':689,'3.egg rice':897,'4.chicken 65':299})
    restaurant.show_menu()
    cart=Cart(restaurant,customer)
    while (True):
        item=input("choose the item 1 or 2 or 3 or 4 or done to complete")
        if item=='1':
            cart.add_items({'noodles':399})
        elif item=='2':
            cart.add_items({'manchuria':689})
        elif item=='3':
            cart.add_items({'egg rice':897})
        elif item=='4':
            cart.add_items({' chicken 65':299})
        else :
            print("choose item from menu only")
        if (item=="done"):
            break
    cart.show_bill()
    amount=cart.calculate_cost()
    payment_option=input("1.google pay 2.phone_pay")
    if (payment_option=='1'):
        payment=google_pay()
        payment.pay(amount)
    else:
        payment=Phone_pay()
        payment.pay(amount)
elif choose_res=='4':
    restaurant=Restaurant("4.palleturi_vantalu",{'1.mudda pappu,avakaya':399,'2.guthi vankaya':689,'3.nattu kodi pulusu raggi sangati':897,'4.chicken with bagara':299})
    restaurant.show_menu()
    cart=Cart(restaurant,customer)
    while (True):
        item=input("choose the item 1 or 2 or 3 or 4 or done to complete")
        if item=='1':
            cart.add_items({'mudda pappu,avakaya':399})
        elif item=='2':
            cart.add_items({'guthi vankaya':689})
        elif item=='3':
            cart.add_items({'nattu kodi pulusu raggi sangati':897})
        elif item=='4':
            cart.add_items({'chicken with bagara':299})
        else :
            print("choose item from menu only")
        if (item=="done"):
            break
    cart.show_bill()
    amount=cart.calculate_cost()
    payment_option=input("1.google pay 2.phone_pay")
    if (payment_option=='1'):
        payment=google_pay()
        payment.pay(amount)
    else:
        payment=Phone_pay()
        payment.pay(amount)
