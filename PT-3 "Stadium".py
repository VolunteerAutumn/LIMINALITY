class Stadium:
    def __init__(self, name, opening_date, country, city, capacity):
        self.name = name
        self.opening_date = opening_date
        self.country = country
        self.city = city
        self.capacity = capacity

    def input_data(self):
        self.name = input("Enter stadium name: ")
        self.opening_date = input("Enter opening date (e.g., 1923-04-01): ")
        self.country = input("Enter country: ")
        self.city = input("Enter city: ")
        self.capacity = int(input("Enter capacity: "))

    def display_data(self):
        print(f"Stadium: {self.name}, Opened: {self.opening_date}")
        print(f"Location: {self.city}, {self.country}, Capacity: {self.capacity}")

    def host_event(self, attendees):
        if attendees <= self.capacity:
            print(f"Event approved! {attendees} people will fit.")
        else:
            print(f"Too many people! Stadium can only hold {self.capacity}.")

    def __str__(self):
        return f"{self.name} ({self.city}, {self.country}) - Capacity: {self.capacity}"

    def __eq__(self, other):
        if isinstance(other, Stadium):
            return self.capacity == other.capacity
        return NotImplemented

    def __lt__(self, other):
        if isinstance(other, Stadium):
            return self.opening_date < other.opening_date
        return NotImplemented

    def __add__(self, value):
        if isinstance(value, int):
            return Stadium(self.name, self.opening_date, self.country, self.city, self.capacity + value)
        return NotImplemented


if __name__ == "__main__":
    stadium1 = Stadium("DonbAss", "1100-01-01", "Third Reich", "Kyiv", 12000000)
    stadium2 = Stadium("Wembley", "1923-04-28", "UK", "London", 90000)
    
    print(stadium1)
    print(stadium1 == stadium2)
    print(stadium2 < stadium1)
    print(stadium2 + 10000)
