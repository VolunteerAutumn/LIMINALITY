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
            discount_amount = self.price * (discount_percentage / 100)
            self.price -= discount_amount
            print(f"Discount of {discount_percentage}% applied. New price: ${self.price:.2f}")
        else:
            print("Invalid discount percentage. Please enter a value between 0 and 100.")

    def __str__(self):
        return (f"Model: {self.model}, Year: {self.year}, Make: {self.make}, "
                f"Engine: {self.engine_volume}L, Color: {self.color}, Price: ${self.price:.2f}")

if __name__ == "__main__":
    auto = Auto("", 0, "", 0.0, "", 0.0)
    auto.input_data()
    auto.display_data()
    
    discount = float(input("Enter discount percentage to apply: "))
    auto.apply_discount(discount)
    print(auto)
