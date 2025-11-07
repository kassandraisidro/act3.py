
print("Welcome to the Product List Manager!")
print("----------------------------------------")

# ---  Input and Store Data ---
products = []
prices = []

while True:
    try:
        num_products = int(input("Enter number of products: "))
        if num_products <= 0:
            print("Please enter a positive number.")
        else:
            break
    except ValueError:
        print("Invalid input. Please enter a number.")

for i in range(num_products):
    name = input(f"Enter product {i + 1} name: ")
    while True:
        try:
            price = float(input(f"Enter price of {name}: "))
            if price < 0:
                print("Price cannot be negative. Try again.")
            else:
                break
        except ValueError:
            print("Invalid price. Please enter a number.")
    products.append(name)
    prices.append(price)

print("----------------------------------------")
print("Product List:")
print(products)
print("Price List:")
print(prices)
print("----------------------------------------")

# ---  Menu and Operations ---
while True:
    print("Choose an action:")
    print("1 - Add a new product")
    print("2 - Remove a product")
    print("3 - Sort products by price")
    print("4 - Search for a product")

    choice = input("Enter your choice: ")

    # 1. Add new product
    if choice == '1':
        new_name = input("Enter new product name: ")
        while True:
            try:
                new_price = float(input(f"Enter price of {new_name}: "))
                if new_price < 0:
                    print("Price cannot be negative.")
                else:
                    break
            except ValueError:
                print("Invalid input. Please enter a number.")
        products.append(new_name)
        prices.append(new_price)
        print(f"{new_name} added successfully!")

    # 2. Remove a product
    elif choice == '2':
        remove_name = input("Enter the product name to remove: ")
        if remove_name in products:
            index = products.index(remove_name)
            products.pop(index)
            prices.pop(index)
            print(f"{remove_name} removed successfully!")
        else:
            print(f"{remove_name} not found in the list.")

    # 3. Sort products by price
    elif choice == '3':
        print("Sort by price:")
        print("1 - Ascending")
        print("2 - Descending")
        sort_choice = input("Enter your choice: ")

        combined = list(zip(products, prices))
        if sort_choice == '1':
            combined.sort(key=lambda x: x[1])
            print("Products sorted in ascending order by price!")
        elif sort_choice == '2':
            combined.sort(key=lambda x: x[1], reverse=True)
            print("Products sorted in descending order by price!")
        else:
            print("Invalid choice. Sorting skipped.")

        # Unzip back to separate lists
        products, prices = zip(*combined)
        products = list(products)
        prices = list(prices)

    # 4. Search for a product
    elif choice == '4':
        search_name = input("Enter product name to search: ")
        if search_name in products:
            index = products.index(search_name)
            print("Product Found!")
            print(f"{search_name} - Price: {prices[index]}")
        else:
            print("Product not found.")

    else:
        print("Invalid choice. Please select from 1 to 4.")

    print("----------------------------------------")
    print("Updated Product List:")
    print(products)
    print("Price List:")
    print(prices)
    print("----------------------------------------")

    # Continue or Exit
    cont = input("Do you want to continue? (yes/no): ").lower()
    if cont != 'yes':
        print("Program terminated.")
        print("Thank you for using the Product List Manager!")
        break
