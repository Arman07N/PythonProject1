from food_item import FoodItem
from menu import Menu
from order import Order
from restaurent import Restaurent
from user import Customer,Admin,Employee

mamar_restaurent=Restaurent("MAMAR DOKAN")

def customer_menu():
    name=input("Enter Your name: ")
    email=input("enter your email: ")
    phone=input("enter your phone: ")
    address=input("enter your address: ")
    customer=Customer(name=name,phone=phone,email=email,address=address)

    while True:
        print("\n")
        print(f"Welcome {customer.name}")
        print("1. View Menu")
        print("2. add item to cart")
        print("3. View Cart")
        print("4. Pay Bill")
        print("5. Exit")

        choice=int(input("Press the Option you want: "))

        if choice==1:
            customer.view_menu(mamar_restaurent)
        elif choice==2:
            item_name=input("enter item name: ")
            item_quantity=int(input("enter item quantity: "))
            customer.add_to_cart(mamar_restaurent,item_name,item_quantity)
        elif choice==3:
            customer.view_cart()
        elif choice==4:   
            customer.pay_bill()
        elif choice==5:
            break
        else : print("Invalid option")


def admin_menu():
    name=input("Enter Your name: ")
    email=input("enter your email: ")
    phone=input("enter your phone: ")
    address=input("enter your address: ")
    admin=Admin(name=name,phone=phone,email=email,address=address)

    while True:
        print("\n")
        print(f"Welcome {admin.name}")
        print("1. Add new Menu")
        print("2. Add new employee")
        print("3. View Employee")
        print("4. View Item")
        print("5. Delete Item")
        print("6. Exit")

        choice=int(input("Press the Option you want: "))

        if choice==1:
            item_name=input("enter item name: ")
            item_price=int(input("enter item price: "))
            item_quantity=int(input("enter item quantity: "))
            item=FoodItem(item_name,item_price,item_quantity)

            admin.add_new_item(mamar_restaurent,item)

        elif choice==2:
            name=input("enter employee name: ")
            phone=input("enter employee phone no: ")
            email=input("enter employee email: ")
            designation=input("enter employee designation: ")
            address=input("enter employee address: ")
            age=int(input("enter employee age: "))
            salary=int(input("enter employee salary: "))
            employee=Employee(name=name, phone=phone, email=email, address=address,age=age,designation=designation,salary=salary)
            admin.add_employee(mamar_restaurent,employee)
           
        elif choice==3:
            admin.view_employee(mamar_restaurent)
        elif choice==4:   
            admin.view_menu(mamar_restaurent)
        elif choice==5:
            item_name=input("enter item name: ")
            admin.delete_item(mamar_restaurent,item_name)
        elif choice==6:
            break
        else : print("Invalid option")

while True:
    print("******* WELCOME TO RMS ********")
    print("1. Admin")
    print("2. Customer")
    print("3. Exit")

    choice=int(input("enter your choice: "))

    if choice==1:
         admin_menu()
       
    elif choice==2:
         customer_menu()
    elif choice==3:
        break
    else : print("invalid option")

