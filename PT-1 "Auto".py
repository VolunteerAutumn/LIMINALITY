class Auto:
    def __init__(self, model, year, make, engine_volume, color, price):
        self.model = model
        self.year = year
        self.make = make
        self.engine_volume = engine_volume
        self.color = color
        self.price = price

    def input_data(self):
        self.model = input("Enter the model: ")
        self.year = int(input("Enter the year: "))
        self.make = input("Enter the make: ")
        self.engine_volume = float(input("Enter the engine volume (in liters): "))
        self.color = input("Enter the color: ")
        self.price = float(input("Enter the price: "))

    def display_data(self):
        print(f"Model: {self.model}")
        print(f"Year: {self.year}")
        print(f"Make: {self.make}")
        print(f"Engine Volume: {self.engine_volume} liters")
        print(f"Color: {self.color}")
        print(f"Price: ${self.price:.2f}")

    def apply_discount(self, discount_percentage):
        if 0 <= discount_percentage <= 100:
            self.price -= self.price * (discount_percentage / 100)
            print(f"New price: ${self.price:.2f}")
        else:
            print("Invalid discount.")

    def __str__(self):
        return f"{self.make} {self.model} ({self.year}), {self.color} - ${self.price:.2f}"

    def __eq__(self, other):
        if isinstance(other, Auto):
            return self.price == other.price
        return NotImplemented

    def __lt__(self, other):
        if isinstance(other, Auto):
            return self.year < other.year
        return NotImplemented

    def __add__(self, value):
        if isinstance(value, (int, float)):
            return Auto(self.model, self.year, self.make, self.engine_volume, self.color, self.price + value)
        return NotImplemented


if __name__ == "__main__":
    car1 = Auto("Yaris", 2007, "Toyota", 1.5, "Black", 10000)
    car2 = Auto("Camry", 2020, "Toyota", 2.5, "White", 25000)
    
    print(car1)
    print(car1 == car2)
    print(car1 < car2)
    print(car1 + 5000)
