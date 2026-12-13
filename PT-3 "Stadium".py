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


if __name__ == "__main__":
    stadium = Stadium("", "", "", "", 0)
    stadium.input_data()
    stadium.display_data()
    
    attendees = int(input("Enter number of attendees for the event: "))
    stadium.host_event(attendees)
