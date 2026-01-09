import time

# ===================== MENUS WITH PRICES =====================

pizza = {
    "Margherita Pizza": 250,
    "Gourmet Pizza": 350,
    "Mushroom Pizza": 300,
    "Jalapeno Pizza": 280,
    "Corn Pizza": 270,
    "Loaded Veg Pizza": 400
}

desserts = {
    "Choco Lava": 150,
    "Ice Cream": 120,
    "Puff Pastry": 100
}

side_dishes = {
    "Garlic Bread": 180,
    "Veg Parcel": 160,
    "Pizza Puff": 90,
    "Pizza Burger": 140
}

cold_drinks = {
    "Coca Cola": 60,
    "Pepsi": 60,
    "Fanta": 60,
    "Thumbs Up": 60
}

# ===================== FUNCTIONS =====================

def choose_item(menu):
    items = list(menu.items())

    for i, (name, price) in enumerate(items, start=1):
        print(f"{i}. {name} - ₹{price}")

    try:
        choice = int(input("Select item number: "))
        if 1 <= choice <= len(items):
            return items[choice - 1]
        else:
            print("❌ Invalid choice")
            return None
    except ValueError:
        print("❌ Please enter a number")
        return None


def add_items(cart):
    while True:
        print("\n1. Pizza\n2. Desserts\n3. Side Dishes\n4. Cold Drinks")

        try:
            category = int(input("Choose category (1-4): "))
        except ValueError:
            print("❌ Invalid input")
            continue

        if category == 1:
            item = choose_item(pizza)
        elif category == 2:
            item = choose_item(desserts)
        elif category == 3:
            item = choose_item(side_dishes)
        elif category == 4:
            item = choose_item(cold_drinks)
        else:
            print("❌ Choose between 1-4")
            continue

        if item:
            name, price = item

            try:
                qty = int(input("Enter quantity: "))
                if qty <= 0:
                    print("❌ Quantity must be at least 1")
                    continue
            except ValueError:
                print("❌ Invalid quantity")
                continue

            # Check if item already exists in cart
            for cart_item in cart:
                if cart_item[0] == name:
                    cart_item[2] += qty
                    print(f"✅ Updated {name} quantity to {cart_item[2]}")
                    break
            else:
                cart.append([name, price, qty])
                print(f"✅ {name} (x{qty}) added to cart")

        more = input("Add more items? (y/n): ").lower()
        if more != 'y':
            break


def remove_item(cart):
    if not cart:
        print("🛒 Cart is empty")
        return

    print("\nYour Cart:")
    for i, (name, price, qty) in enumerate(cart, start=1):
        print(f"{i}. {name} - ₹{price} x {qty}")

    try:
        choice = int(input("Enter item number to remove: "))
        if 1 <= choice <= len(cart):
            removed = cart.pop(choice - 1)
            print(f"❌ Removed {removed[0]}")
        else:
            print("❌ Invalid number")
    except ValueError:
        print("❌ Please enter a number")


def print_receipt(cart):
    print("\n" + "=" * 40)
    print("           DOMINO'S RECEIPT")
    print("=" * 40)

    total = 0
    for name, price, qty in cart:
        cost = price * qty
        print(f"{name:<20} ₹{price} x {qty} = ₹{cost}")
        total += cost

    print("-" * 40)
    print(f"{'TOTAL':<28} ₹{total}")
    print("=" * 40)
    print("❤️ Thank you for ordering!")
    time.sleep(1)
    print("🚚 Your food will be delivered in 10 minutes")

# ===================== MAIN PROGRAM =====================

def main():
    cart = []

    print("🍕 Welcome to Domino's 🍕")

    while True:
        print("\n1. Add Items")
        print("2. Remove Item")
        print("3. View Receipt & Checkout")
        print("4. Exit")

        try:
            choice = int(input("Choose option: "))
        except ValueError:
            print("❌ Invalid input")
            continue

        if choice == 1:
            add_items(cart)
        elif choice == 2:
            remove_item(cart)
        elif choice == 3:
            if cart:
                print_receipt(cart)
                break
            else:
                print("🛒 Cart is empty")
        elif choice == 4:
            print("👋 Goodbye!")
            break
        else:
            print("❌ Choose between 1-4")


main()
