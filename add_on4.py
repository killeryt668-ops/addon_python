cart = []   



def add_item():
    price = float(input("Enter item price: "))
    cart.append(price)
    print("Item added to cart.\n")



def remove_item():
    price = float(input("Enter price of item to remove: "))
    if price in cart:
        cart.remove(price)
        print("Item removed from cart.\n")
    else:
        print("Item not found in cart.\n")


def calculate_total():
    total = sum(cart)
    print("Total Bill =", total)
    return total



def apply_discount(total):
    discount = float(input("Enter discount percentage: "))
    final_amount = total - (total * discount / 100)
    print("Final Amount after discount =", final_amount, "\n")



while True:
    print("------ SHOPPING CART MENU ------")
    print("1. Add Item")
    print("2. Remove Item")
    print("3. Calculate Total Bill")
    print("4. Apply Discount")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        add_item()

    elif choice == '2':
        remove_item()

    elif choice == '3':
        total = calculate_total()

    elif choice == '4':
        total = calculate_total()
        apply_discount(total)

    elif choice == '5':
        print("Thank you for shopping!")
        break

    else:
        print("Invalid choice. Try again.\n")
