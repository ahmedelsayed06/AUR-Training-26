def show_stock(stock):
    print("\nStock:")
    i = 1

    for name in stock:
        print(str(i) + ". " + name + ": " + str(stock[name]))
        i += 1


try:
    stock = {}

    with open("stock.txt", "r") as file:
        for line in file:
            line = line.strip()

            if line == "":
                continue

            parts = line.split(",")

            if len(parts) != 2:
                raise ValueError

            name = parts[0].strip().lower()
            amount = int(parts[1].strip())

            if name == "" or amount < 0:
                raise ValueError

            stock[name] = amount

except FileNotFoundError:
    print("stock.txt was not found.")
    exit()

except:
    print("There is an error in stock.txt.")
    exit()


while True:
    print("\n1. Add stock")
    print("2. Remove stock")
    print("3. Show stock")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        show_stock(stock)

        item = input("\nEnter the stock name or id: ")

        if item.isdigit():
            item_id = int(item)

            if item_id < 1 or item_id > len(stock):
                print("Invalid id.")
                continue

            name = list(stock.keys())[item_id - 1]

        else:
            name = item.lower()

        amount = input("Enter how much to add: ")

        if not amount.isdigit() or int(amount) <= 0:
            print("Invalid amount.")
            continue

        amount = int(amount)

        if name in stock:
            stock[name] = stock[name] + amount
        else:
            stock[name] = amount

        print("Stock updated successfully.")


    elif choice == "2":
        show_stock(stock)

        item = input("\nEnter the stock name or id: ")

        if item.isdigit():
            item_id = int(item)

            if item_id < 1 or item_id > len(stock):
                print("Invalid id.")
                continue

            name = list(stock.keys())[item_id - 1]

        else:
            name = item.lower()

            if name not in stock:
                print("This stock does not exist.")
                continue

        amount = input("Enter how much to remove: ")

        if not amount.isdigit() or int(amount) <= 0:
            print("Invalid amount.")
            continue

        amount = int(amount)

        if amount > stock[name]:
            print("You cannot remove more than the available stock.")
            continue

        stock[name] = stock[name] - amount

        print("Stock updated successfully.")


    elif choice == "3":
        show_stock(stock)


    elif choice == "4":
        with open("stock.txt", "w") as file:
            for name in stock:
                file.write(name + "," + str(stock[name]) + "\n")

        print("Stock saved.")
        print("Goodbye!")
        break


    else:
        print("Invalid choice. Enter 1, 2, 3 or 4.")
