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

    def __str__(self):
        return f"'{self.title}' by {self.author} ({self.year}) - ${self.price:.2f}"

    def __eq__(self, other):
        if isinstance(other, Book):
            return self.title == other.title and self.author == other.author
        return NotImplemented

    def __lt__(self, other):
        if isinstance(other, Book):
            return self.year < other.year
        return NotImplemented

    def __add__(self, value):
        if isinstance(value, (int, float)):
            return Book(self.title, self.year, self.publisher, self.genre, self.author, self.price + value)
        return NotImplemented


if __name__ == "__main__":
    book1 = Book("War and Peace", 1869, "The Russian Messenger", "Novel", "Leo Tolstoy", 20.00)
    book2 = Book("1984", 1949, "Secker & Warburg", "Dystopian", "George Orwell", 15.00)
    
    print(book1)
    print(book1 == book2)
    print(book2 < book1)
    print(book1 + 5)
