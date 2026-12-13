class Book:
    def __init__(self, title, year, publisher, genre, author, price):
        self.title = title
        self.year = year
        self.publisher = publisher
        self.genre = genre
        self.author = author
        self.price = price

    def input_data(self):
        self.title = input("Enter the title: ")
        self.year = int(input("Enter the year: "))
        self.publisher = input("Enter the publisher: ")
        self.genre = input("Enter the genre: ")
        self.author = input("Enter the author: ")
        self.price = float(input("Enter the price: "))

    def display_data(self):
        print(f"Title: {self.title}, Year: {self.year}, Publisher: {self.publisher}")
        print(f"Genre: {self.genre}, Author: {self.author}, Price: ${self.price:.2f}")

    def apply_discount(self, discount_percentage):
        if 0 <= discount_percentage <= 100:
            self.price -= self.price * (discount_percentage / 100)
            print(f"New price: ${self.price:.2f}")
        else:
            print("Invalid discount.")

    def is_classic(self):
        return self.year < 1950


if __name__ == "__main__":
    book = Book("", 0, "", "", "", 0.0)
    book.input_data()
    book.display_data()

    discount = float(input("Enter discount percentage: "))
    book.apply_discount(discount)

    if book.is_classic():
        print("This book is a classic.")
    else:
        print("This book is not a classic.")
