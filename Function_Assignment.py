# QN.NO1

items = ['sql', '123', 'python']
value = list(filter(lambda x: x.isalpha(), items))
print(value)


# QN.NO2

products = [
    {'id': 1, 'name': 'laptop', 'category': 'electronics',
        'price': 1200, 'instock': True},
    {'id': 2, 'name': 'smartphone', 'category': 'electronics',
        'price': 800, 'instock': False}
]
instock = list(filter(lambda x: x['instock'], products))
print(instock)


#QN.NO3
def calculate_sum(start,end):
    total=0
    for i in range(start,end+1):
        total+=i
    return total
print(calculate_sum(1,5))


#QN.NO4
def add(a,b):
    return a+b
def sub(a,b):
    return a-b
def mul(a,b):
    return a*b
def div(a,b):
    if b==0:
        return "Erroe! Division by zero is not allowed"
    return a/b
def calculator():
    print("\n---Simple Calculator---")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Exit")
    while True:
          choice=int(input("Enter your choice (1-5) : "))
          if choice==5:
              print("You choce to exit from the calculator. Bye!")
              break
          a=float(input("Enter the first number : "))
          b=float(input("Enter the second number : "))
          if choice==1:
              print("Result:",add(a,b))
          elif choice==2:
              print("Result:",sub(a,b))
          elif choice==3:
              print("Result:",mul(a,b))
          elif choice==4:
              print("Result:",div(a,b))
          else:
              print("Invalid Choice")
Calculator()



# QN.NO5

course = [{'title': 'Ancient Civilizations', 'genre': 'history'}, {'title': 'Corporate'
                                                                   'Finance', 'genre': 'commerce'}, {'title': 'Modern World History', 'genre': 'history'}]
value = list(filter(lambda x: x['genre'] == 'history', course))
print(value)


# QN.NO6

emails = [
    'ram.sharma@gmail.com',
    'spam@hooya.com',
    'virus@malware.net',
    'shyam.kumar@workcorp.com'
]
value = list(filter(lambda x: x.endswith('@hooya.com')
             or x.endswith('@malware.net'), emails))
print(value)


# QN.NO7

price = [100, 50, 200, 75]
value = list(map(lambda x: x*0.8, price))
print(value)


# QN.NO8

def skip_two(lst):
    return lst[1:12:3]
data = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n']
result = skip_two(data)
print(result)


# QN.NO9

def remove_at_idx(lst, idx):
    return lst[:idx] + lst[idx+1:]
user_input = input("Enter elements of the list separated by commas: ")
lst = user_input.split(",")
idx = int(input("Enter the index of the element to remove: "))
new_list = remove_at_idx(lst, idx)
print("Original list:", lst)
print("New list after removal:", new_list)


# QN.NO10

def clean_message(text):
    cleaned = ""
    for i in text:
        if i.isalnum():
            cleaned += i
        else:
            cleaned += "#"
    return cleaned
user_input = input("Enter your message: ")
result = clean_message(user_input)
print("Cleaned message:", result)


# QN.NO11

users_db = {}
def register_user(username, password, email):
    if username in users_db:
        return "Username already exists"
    else:
        users_db[username] = {
            "password": password,
            "email": email
        }
        return f"Registration successful for {username}"
def login_user(username, password):
    if username not in users_db:
        return "User not found"
    elif users_db[username]["password"] != password:
        return "Incorrect password"
    else:
        return f"Welcome back, {username}"
def main():
    while True:
        print("\n--- User System ---")
        print("1. Register")
        print("2. Login")
        print("3. Exit")

        choice = input("Enter your choice (1/2/3): ")

        if choice == "1":
            username = input("Enter username: ")
            password = input("Enter password: ")
            email = input("Enter email: ")
            print(register_user(username, password, email))

        elif choice == "2":
            username = input("Enter username: ")
            password = input("Enter password: ")
            print(login_user(username, password))

        elif choice == "3":
            print("Exiting program. Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")
if __name__ == "__main__":
    main()


# QN.NO12

inventory = [
    {'name': 'Laptop', 'price': 50000, 'quantity': 5}
]


def show_menu():
    print("\n--- Inventory Management Menu ---")
    print("1. Add new product")
    print("2. View all products")
    print("3. Update product details")
    print("4. Delete a product")
    print("5. Calculate total inventory value")
    print("6. Exit")


def add_product():
    name = input("Enter product name: ").strip()

    for product in inventory:
        if product['name'].lower() == name.lower():
            print(" Product already exists!")
            return

    try:
        price = float(input("Enter product price: "))
        quantity = int(input("Enter product quantity: "))
        if price <= 0 or quantity <= 0:
            print(" Price and quantity must be positive numbers!")
            return
    except ValueError:
        print(" Invalid input! Price must be a number and quantity must be an integer.")
        return

    inventory.append({'name': name, 'price': price, 'quantity': quantity})
    print(f" Product '{name}' added successfully!")


def view_products():
    if not inventory:
        print(" Inventory is empty.")
        return

    print("\n--- Product List ---")
    print(f"{'Name':<15}{'Price':<10}{'Quantity':<10}")
    print("-" * 35)
    for product in inventory:
        print(
            f"{product['name']:<15}{product['price']:<10}{product['quantity']:<10}")


def update_product():
    name = input("Enter product name to update: ").strip()
    for product in inventory:
        if product['name'].lower() == name.lower():
            try:
                price = float(input("Enter new price: "))
                quantity = int(input("Enter new quantity: "))
                if price <= 0 or quantity <= 0:
                    print(" Price and quantity must be positive numbers!")
                    return
            except ValueError:
                print(
                    " Invalid input! Price must be a number and quantity must be an integer.")
                return

            product['price'] = price
            product['quantity'] = quantity
            print(f" Product '{name}' updated successfully!")
            return
    print("Product not found!")


def delete_product():
    name = input("Enter product name to delete: ").strip()
    for product in inventory:
        if product['name'].lower() == name.lower():
            inventory.remove(product)
            print(f"Product '{name}' deleted successfully!")
            return
    print("Product not found!")


def calculate_total_value():
    total_value = sum(product['price'] * product['quantity']
                      for product in inventory)
    print(f"Total inventory value: {total_value}")


while True:
    show_menu()
    choice = input("Enter your choice (1-6): ").strip()

    if choice == '1':
        add_product()
    elif choice == '2':
        view_products()
    elif choice == '3':
        update_product()
    elif choice == '4':
        delete_product()
    elif choice == '5':
        calculate_total_value()
    elif choice == '6':
        print(" Exiting program")
        break
    else:
        print("Invalid choice! Please enter a number between 1 and 6.")


# QN.NO13

contacts = [
    {'name': 'Ram kc', 'phone': '9801234567', 'email': 'ram@email.com'}
]


def show_menu():
    print("\n--- Contact Management Menu ---")
    print("1. Add contact")
    print("2. Display all contacts")
    print("3. Search contact by name")
    print("4. Update contact information")
    print("5. Delete contact")
    print("6. Sort contacts alphabetically")
    print("7. Exit")


def validate_phone(phone):
    return phone.isdigit() and len(phone) == 10


def validate_email(email):
    return "@" in email and "." in email


def is_duplicate(name):
    for contact in contacts:
        if contact['name'].lower() == name.lower():
            return True
    return False


def add_contact():
    name = input("Enter name: ").strip()
    if is_duplicate(name):
        print("Contact already exists!")
        return

    phone = input("Enter phone (10 digits): ").strip()
    if not validate_phone(phone):
        print("Invalid phone number format!")
        return

    email = input("Enter email: ").strip()
    if not validate_email(email):
        print("Invalid email format!")
        return

    contacts.append({'name': name, 'phone': phone, 'email': email})
    print(f"Contact '{name}' added successfully!")


def display_contacts():
    if not contacts:
        print("No contacts available.")
        return

    print("\n--- Contact List ---")
    print(f"{'Name':<20}{'Phone':<15}{'Email':<25}")
    print("-" * 60)
    for contact in contacts:
        print(
            f"{contact['name']:<20}{contact['phone']:<15}{contact['email']:<25}")


def search_contact():
    name = input("Enter name to search: ").strip()
    for contact in contacts:
        if contact['name'].lower() == name.lower():
            print("\nContact found:")
            print(f"Name: {contact['name']}")
            print(f"Phone: {contact['phone']}")
            print(f"Email: {contact['email']}")
            return
    print("Contact not found!")


def update_contact():
    name = input("Enter name to update: ").strip()
    for contact in contacts:
        if contact['name'].lower() == name.lower():
            phone = input("Enter new phone (10 digits): ").strip()
            if not validate_phone(phone):
                print("Invalid phone number format!")
                return

            email = input("Enter new email: ").strip()
            if not validate_email(email):
                print("Invalid email format!")
                return

            contact['phone'] = phone
            contact['email'] = email
            print(f"Contact '{name}' updated successfully!")
            return
    print("Contact not found!")


def delete_contact():
    name = input("Enter name to delete: ").strip()
    for contact in contacts:
        if contact['name'].lower() == name.lower():
            contacts.remove(contact)
            print(f"Contact '{name}' deleted successfully!")
            return
    print("Contact not found!")


def sort_contacts():
    contacts.sort(key=lambda x: x['name'].lower())
    print("Contacts sorted alphabetically!")


while True:
    show_menu()
    choice = input("Enter your choice (1-7): ").strip()

    if choice == '1':
        add_contact()
    elif choice == '2':
        display_contacts()
    elif choice == '3':
        search_contact()
    elif choice == '4':
        update_contact()
    elif choice == '5':
        delete_contact()
    elif choice == '6':
        sort_contacts()
    elif choice == '7':
        print("Exiting program. Goodbye!")
        break
    else:
        print("Invalid choice! Please enter a number between 1 and 7.")
