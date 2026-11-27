class Customer:
    """stores customer information"""

    nextCustomerID = 1

    def __init__(self, strLastName, strPhoneNumber):
        """
        creates a customer with a unique id

        inputs:
            strLastName - customer last name
            strPhoneNumber - customer phone number
        """
        self.strLastName = strLastName
        self.strPhoneNumber = strPhoneNumber
        self.intCustomerID = Customer.nextCustomerID

        Customer.nextCustomerID += 1

    def display(self):
        """displays customer information"""
        print("Customer ID:", self.intCustomerID)
        print("Last Name:", self.strLastName)
        print("Phone Number:", self.strPhoneNumber)
        print()


class Rental:
    """stores rental information"""

    nextRentalID = 1

    def __init__(self, intCustomerID, intSkis, intSnowboards, intHours):
        """
        creates a rental with a unique id

        inputs:
            intCustomerID - customer id
            intSkis - number of skis
            intSnowboards - number of snowboards
            intHours - rental hours
        """
        self.intRentalID = Rental.nextRentalID
        self.intCustomerID = intCustomerID
        self.intSkis = intSkis
        self.intSnowboards = intSnowboards
        self.intHours = intHours
        self.isClosed = False

        Rental.nextRentalID += 1

    def calculate_cost(self):
        """returns the total rental cost in dollars"""
        return (self.intSkis * 15 + self.intSnowboards * 10) * self.intHours

    def display(self):
        """displays rental information"""
        print("Rental ID:", self.intRentalID)
        print("Customer ID:", self.intCustomerID)
        print("Skis Rented:", self.intSkis)
        print("Snowboards Rented:", self.intSnowboards)
        print("Rental Hours:", self.intHours)
        print("Total Cost: $", self.calculate_cost(), sep="")

        if self.isClosed:
            print("Status: Closed")
        else:
            print("Status: Open")

        print()


class Shop:
    """manages customers and rentals and inventory"""

    def __init__(self, intNumberOfSkis=50, intNumberOfSnowboards=50):
        """
        creates the rental shop

        inputs:
            intNumberOfSkis - starting ski inventory
            intNumberOfSnowboards - starting snowboard inventory
        """
        self.customer_list = []
        self.rental_list = []
        self.intTotalIncome = 0

        self.setup_inventory(intNumberOfSkis, intNumberOfSnowboards)

    def setup_inventory(self, intNumberOfSkis, intNumberOfSnowboards):
        """
        sets the available inventory

        inputs:
            intNumberOfSkis - available skis
            intNumberOfSnowboards - available snowboards
        """
        self.intNumberOfSkis = intNumberOfSkis
        self.intNumberOfSnowboards = intNumberOfSnowboards

    def find_customer(self, intCustomerIDtoFind):
        """
        input - customer id
        returns the matching customer or none
        """
        for customer in self.customer_list:
            if customer.intCustomerID == intCustomerIDtoFind:
                return customer

        return None

    def find_rental(self, intRentalID):
        """
        input - rental id
        returns the matching rental or none
        """
        for rental in self.rental_list:
            if rental.intRentalID == intRentalID:
                return rental

        return None

    def find_rentals_for_customer(self, intCustomerID):
        """
        input - customer id
        returns a list of the customer's rentals
        """
        rentals = []

        for rental in self.rental_list:
            if rental.intCustomerID == intCustomerID:
                rentals.append(rental)

        return rentals

    def add_customer(self, strLastName, strPhoneNumber):
        """
        adds a new customer

        inputs:
            strLastName - customer last name
            strPhoneNumber - customer phone number

        returns the new customer
        """
        customer = Customer(strLastName, strPhoneNumber)
        self.customer_list.append(customer)

        print("Customer added successfully!")
        print("Customer ID:", customer.intCustomerID)

        return customer

    def new_rental(self, intCustomerID, intSkis, intSnowboards, intHours):
        """
        creates a new rental if equipment is available

        inputs:
            intCustomerID - customer id
            intSkis - number of skis
            intSnowboards - number of snowboards
            intHours - rental hours

        returns the new rental or none if unsuccessful
        """
        if self.find_customer(intCustomerID) is None:
            print("Customer not found.")
            return None

        if intSkis < 0 or intSnowboards < 0 or intHours <= 0:
            print("Invalid rental information.")
            return None

        if intSkis == 0 and intSnowboards == 0:
            print("You must rent at least one item.")
            return None

        if intSkis > self.intNumberOfSkis or intSnowboards > self.intNumberOfSnowboards:
            print("Not enough equipment available.")
            return None

        rental = Rental(intCustomerID, intSkis, intSnowboards, intHours)
        self.rental_list.append(rental)

        self.intNumberOfSkis -= intSkis
        self.intNumberOfSnowboards -= intSnowboards

        print("Rental created successfully!")
        print("Rental ID:", rental.intRentalID)

        return rental

    def complete_rental(self, intRentalID):
        """
        completes a rental and returns equipment

        input - rental id
        returns true if successful or false otherwise
        """
        rental = self.find_rental(intRentalID)

        if rental is None:
            print("Rental not found.")
            return False

        if rental.isClosed:
            print("This rental is already closed.")
            return False

        rental.isClosed = True

        self.intNumberOfSkis += rental.intSkis
        self.intNumberOfSnowboards += rental.intSnowboards

        intCost = rental.calculate_cost()
        self.intTotalIncome += intCost

        print("Rental completed successfully!")
        print("Total Charge: $", intCost, sep="")

        return True

    def display_open_rentals(self):
        """displays all open rentals"""
        found = False

        for rental in self.rental_list:
            if not rental.isClosed:
                rental.display()
                found = True

        if not found:
            print("No open rentals.")

    def display_inventory(self):
        """displays available equipment"""
        print("Available Skis:", self.intNumberOfSkis)
        print("Available Snowboards:", self.intNumberOfSnowboards)

    def display_statistics(self):
        """displays shop income and rental statistics"""
        intClosedRentals = 0

        for rental in self.rental_list:
            if rental.isClosed:
                intClosedRentals += 1

        print("Total Income: $", self.intTotalIncome, sep="")
        print("Total Customers:", len(self.customer_list))
        print("Total Rentals:", len(self.rental_list))
        print("Completed Rentals:", intClosedRentals)
        print("Open Rentals:", len(self.rental_list) - intClosedRentals)