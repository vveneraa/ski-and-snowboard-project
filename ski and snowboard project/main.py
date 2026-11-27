from rental_classes import Shop


def get_integer(strPrompt):
    """
    input - prompt for the user
    returns a valid integer
    """
    while True:
        try:
            return int(input(strPrompt))
        except ValueError:
            print("Please enter a valid whole number.")


def add_customer(shop):
    """
    adds a customer using user input
    input - shop object
    """
    strLastName = input("Enter last name: ").strip()
    strPhoneNumber = input("Enter phone number: ").strip()

    if strLastName == "" or strPhoneNumber == "":
        print("Please fill in all information.")
    else:
        shop.add_customer(strLastName, strPhoneNumber)


def show_customer(shop):
    """
    displays a customer using their id
    input - shop object
    """
    intCustomerID = get_integer("Enter customer ID: ")
    customer = shop.find_customer(intCustomerID)

    if customer is None:
        print("Customer not found.")
    else:
        customer.display()


def show_customer_rentals(shop):
    """
    displays all rentals for a customer
    input - shop object
    """
    intCustomerID = get_integer("Enter customer ID: ")

    if shop.find_customer(intCustomerID) is None:
        print("Customer not found.")
        return

    rentals = shop.find_rentals_for_customer(intCustomerID)

    if len(rentals) == 0:
        print("No rentals found.")
    else:
        for rental in rentals:
            rental.display()


def make_rental(shop):
    """
    creates a rental using user input
    input - shop object
    """
    strAnswer = input("Do you have a customer ID? (y/n): ").lower()

    if strAnswer != "y":
        print("Please use the Add a New Customer option first.")
        return

    intCustomerID = get_integer("Enter customer ID: ")

    if shop.find_customer(intCustomerID) is None:
        print("Customer not found.")
        return

    shop.display_inventory()

    intSkis = get_integer("Number of skis: ")
    intSnowboards = get_integer("Number of snowboards: ")
    intHours = get_integer("Number of rental hours: ")

    shop.new_rental(intCustomerID, intSkis, intSnowboards, intHours)


def return_rental(shop):
    """
    completes a rental using its id
    input - shop object
    """
    intRentalID = get_integer("Enter rental ID: ")
    shop.complete_rental(intRentalID)


def testing_demo():
    """tests customers and rentals and inventory"""
    shop = Shop()

    print("\n--- Creating Customers ---")
    customer1 = shop.add_customer("Smith", "555-0101")
    customer2 = shop.add_customer("Johnson", "555-0102")
    customer3 = shop.add_customer("Williams", "555-0103")

    print("\n--- Customer Information ---")
    customer1.display()
    customer2.display()
    customer3.display()

    print("\n--- Starting Inventory ---")
    shop.display_inventory()

    print("\n--- Creating Rentals ---")
    rental1 = shop.new_rental(customer1.intCustomerID, 5, 2, 4)
    rental2 = shop.new_rental(customer2.intCustomerID, 2, 0, 3)
    rental3 = shop.new_rental(customer3.intCustomerID, 0, 3, 2)

    print("\n--- Open Rentals ---")
    shop.display_open_rentals()

    print("\n--- Remaining Inventory ---")
    shop.display_inventory()

    print("\n--- Returning Rentals ---")
    shop.complete_rental(rental1.intRentalID)
    shop.complete_rental(rental2.intRentalID)
    shop.complete_rental(rental3.intRentalID)

    print("\n--- Final Inventory ---")
    shop.display_inventory()

    print("\n--- Shop Statistics ---")
    shop.display_statistics()


def main():
    """creates the shop and runs the main menu"""
    shop = Shop()

    while True:
        print("\n===== Ski and Snowboard Rental Shop =====")
        print("1. Add a New Customer")
        print("2. Display Customer Information")
        print("3. Display Customer Rentals")
        print("4. Display Open Rentals")
        print("5. Make a New Rental")
        print("6. Return a Rental")
        print("7. Display Inventory")
        print("8. Display Statistics")
        print("9. Run Testing Demo")
        print("0. Exit")

        strChoice = input("Enter your choice: ")

        if strChoice == "1":
            add_customer(shop)
        elif strChoice == "2":
            show_customer(shop)
        elif strChoice == "3":
            show_customer_rentals(shop)
        elif strChoice == "4":
            shop.display_open_rentals()
        elif strChoice == "5":
            make_rental(shop)
        elif strChoice == "6":
            return_rental(shop)
        elif strChoice == "7":
            shop.display_inventory()
        elif strChoice == "8":
            shop.display_statistics()
        elif strChoice == "9":
            testing_demo()
        elif strChoice == "0":
            print("Thank you for visiting!")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()