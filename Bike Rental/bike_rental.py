class BikeRental:
    stock = 100

    def __init__(self):
        print("Welcome to Bike Rental Shop!")

    def displayStock(self):
        print(f"Available Bikes: {BikeRental.stock}")


class Customer:
    def __init__(self, number_of_bikes, rental_basis, duration):
        self.number_of_bikes = number_of_bikes
        self.rental_basis = rental_basis.lower()
        self.duration = duration
        self.bill = 0

    def rentBike(self):
        if self.number_of_bikes <= 0:
            print("Number of bikes should be positive.")
            return

        if self.number_of_bikes > BikeRental.stock:
            print(f"Only {BikeRental.stock} bikes are available.")
            return

        BikeRental.stock -= self.number_of_bikes
        print(f"{self.number_of_bikes} bike(s) rented successfully.")
        print(f"Remaining bikes: {BikeRental.stock}")

    def returnBike(self):
        if self.rental_basis == "day":
            self.bill = self.number_of_bikes * 100 * self.duration

        elif self.rental_basis == "week":
            self.bill = self.number_of_bikes * 500 * self.duration

        else:
            print("Invalid rental basis.")
            return

        if 3 <= self.number_of_bikes <= 5:
            print("30% Family Discount Applied!")
            self.bill *= 0.7

        BikeRental.stock += self.number_of_bikes

        print(f"Total Bill: ₹{self.bill}")
        print(f"Available Bikes: {BikeRental.stock}")


shop = BikeRental()
shop.displayStock()

customer = Customer(4, "day", 2)
customer.rentBike()
customer.returnBike()