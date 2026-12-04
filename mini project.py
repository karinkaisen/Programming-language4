
inventory = {}

while True:
    print("\n===== Warehouse Management =====")
    print("1. Add Product")
    print("2. Sell Product")
    print("3. Show Inventory")
    print("4. Calculate Total Value")
    print("5. Exit")

    choice = input("Enter your choice: ")

    # Add product
    if choice == "1":
        name = input("Enter product name: ")
        price = int(input("Enter product price: "))
        quantity = int(input("Enter product quantity: "))

        if price <= 0 or quantity <= 0:
            print("Price and quantity must be positive!")

        elif name in inventory:
            inventory[name]["quantity"] += quantity
            inventory[name]["price"] = price
            print("Product quantity updated!")

        else:
            inventory[name] = {
                "price": price,
                "quantity": quantity
            }

            print("Product added successfully!")

    # Sell product
    elif choice == "2":
        name = input("Enter product name: ")

        if name in inventory:
            quantity = int(input("Enter quantity to sell: "))

            if quantity <= 0:
                print("Invalid quantity!")

            elif quantity <= inventory[name]["quantity"]:
                inventory[name]["quantity"] -= quantity
                print("Sale completed successfully!")

            else:
                print("Not enough products in stock!")

        else:
            print("Product not found!")

    # Show inventory
    elif choice == "3":
        print("\n----- Inventory Report -----")

        if len(inventory) == 0:
            print("Inventory is empty!")

        else:
            for name, info in inventory.items():
                print("Product:", name)
                print("Price:", info["price"], "Rial")
                print("Quantity:", info["quantity"])
                print("--------------------")

    # Calculate total Value
    elif choice == "4":
        total = 0

        for name, info in inventory.items():
            total += info["price"] * info["quantity"]

        print("Total Inventory Value:", total, "Rial")

    # Exit
    elif choice == "5":
        print("Goodbye!")
        break

    else:
        print("Invalid choice! Please try again.")
