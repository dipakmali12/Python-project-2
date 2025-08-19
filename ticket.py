#  Ticket Booking Management System (OOP + Exception Handling)



class Movie:
    def __init__(self, title, price):
        self.title = title
        self.price = price


class Theater:
    def __init__(self, name, total_seats):
        self.name = name
        self.total_seats = total_seats
        self.available_seats = total_seats

    def book_seats(self, count):
        if count <= 0:
            return "Invalid seat number!"
        if count > self.available_seats:
            return f" Only {self.available_seats} seats available!"
        self.available_seats -= count

    def cancel_seats(self, count):
        self.available_seats += count


class Ticket:
    ticket_counter = 1

    def __init__(self, movie, theater, seats):
        self.id = Ticket.ticket_counter
        Ticket.ticket_counter += 1
        self.movie = movie
        self.theater = theater
        self.seats = seats
        self.amount = seats * movie.price

    def show_ticket(self):
        print(f"[ Ticket ID: {self.id}] {self.movie.title} | Seats: {self.seats} | Amount: ₹{self.amount}")


class TicketSystem:
    def __init__(self):
        self.tickets = {}

    def book_ticket(self, movie, theater, seats):
        try:
            theater.book_seats(seats)
            ticket = Ticket(movie, theater, seats)
            self.tickets[ticket.id] = ticket
            print(" Ticket Booked Successfully!")
            ticket.show_ticket()
        except Exception as e:
            print(e)

    def cancel_ticket(self, ticket_id):
        if ticket_id in self.tickets:
            ticket = self.tickets.pop(ticket_id)
            ticket.theater.cancel_seats(ticket.seats)
            print(f" Ticket {ticket_id} Cancelled Successfully!")
        else:
            print(" Ticket not found!")

    def search_ticket(self, ticket_id):
        if ticket_id in self.tickets:
            print("Ticket Found:")
            self.tickets[ticket_id].show_ticket()
        else:
            print("Ticket not found!")

    def show_bill(self):
        if not self.tickets:
            print(" No tickets booked yet!")
            return
        total = 0
        print("\n----- All Booked Tickets -----")
        for t in self.tickets.values():
            t.show_ticket()
            total += t.amount
        print(f" Total Bill = ₹{total}")
        print("-------------------------------")


# ----------- Demonstration (No while, no if) -----------
movie = Movie("Pushpa 2", 200)
theater = Theater("PVR Cinema", 10)
system = TicketSystem()

# Book tickets
system.book_ticket(movie, theater, 3)
system.book_ticket(movie, theater, 2)

# Search a ticket
system.search_ticket(1)

# Cancel a ticket
system.cancel_ticket(2)

# Show bill
system.show_bill()
