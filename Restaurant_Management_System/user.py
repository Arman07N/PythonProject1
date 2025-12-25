#admin
#employee
#customer

from abc import ABC
from order import Order
class User(ABC):
    def __init__(self,name,phone,email,address):
        self.name=name
        self.phone=phone
        self.email=email
        self.address=address

class Customer(User):
    def __init__(self, name, phone, email, address): 
        super().__init__(name, phone, email, address)
        self.cart=Order()
    def view_menu(self,restaurent):
        restaurent.menu.show_menu()
    def add_to_cart(self,restaurent,item_name,quantity):
        item=restaurent.menu.find_item(item_name) 
        print(item)
        if item :
            if quantity>item.quantity:
                print("eto beshi item  nai")
            else:
                item.quantity=quantity
                self.cart.add_item(item)
                print('Item added')
        else :
            print('item not found')  
    def view_cart(self):
        print("*****view Cart*****")
        print("Name\tprice\tquantity")
        for item , quantity in self.cart.items.items():
            print(f"{item.name}\t{item.price}\t{item.quantity}")
        print(f"total price: {self.cart.total_price}")
    def pay_bill(self):
        print(f"total {self.cart.total_price} paid successfully")
        self.cart.clear()

        
class Employee(User):

    def __init__(self, name, phone, email, address,age,designation,salary):
        self.age=age
        self.designation=designation
        self.salary=salary
        super().__init__(name, phone, email, address)

# em=Employee('sm',9292,'su@gmail','janina',22,'Chef',10000)
# print(em.name)

class Admin(User):

    def __init__(self, name, phone, email, address):
        super().__init__(name, phone, email, address)
       
    
    def add_employee(self,restaurent,employee):
        restaurent.add_employee(employee)
    def view_employee(self,restaurent):
        restaurent.view_employee()
    
    def add_new_item(self,restaurent,item):
        restaurent.menu.add_menu_item(item)

    def delete_item(self,restaurent,item):
        restaurent.menu.remove_item(item)
    def view_menu(self,restaurent):
        restaurent.menu.show_menu()
  




        

# rest=Restaurent('Mamar dokan')
# mn=Menu()
# item1=FoodItem("pizza",200,10)
# item2=FoodItem("Kacchi",300,5)
# admin=Admin('Arman','kochupora@gamail',13344,'dhaka')
# admin.add_new_item(rest,item1)
# admin.add_new_item(rest,item2)
# #mn.show_menu()

# cs1=Customer('Rah','kochu@gamail',12344,'dhaka')
# cs1.view_menu(rest)

# item_name=input("Enter item name: ")
# item_quantity = int(input("Enter item quantity: "))


# cs1.add_to_cart(rest,item_name,item_quantity)
# cs1.view_cart()
