
def generate_bill(product, price, qty, tax_function):
    subtotal = price * qty
    tax = tax_function(subtotal)   
    
    total = subtotal + tax

    print("\n------ BILL ------")
    print("Product:", product)
    print("Price:", price)
    print("Quantity:", qty)
    print("Subtotal:", subtotal)
    print("Tax:", tax)
    print("Total Amount:", total)
    print("------------------\n")


def india_tax(amount):
    return amount * 0.18

def uae_tax(amount):
    return amount * 0.05


def usa_tax(amount):
    return amount * 0.07


print("Select Region: 1. India  2. UAE  3. USA")
choice = input("Enter choice: ")

product = input("Enter product name: ")
price = float(input("Enter price: "))
qty = int(input("Enter quantity: "))

if choice == '1':
    generate_bill(product, price, qty, india_tax)
elif choice == '2':
    generate_bill(product, price, qty, uae_tax)
elif choice == '3':
    generate_bill(product, price, qty, usa_tax)
else:
    print("Invalid region selected!")
