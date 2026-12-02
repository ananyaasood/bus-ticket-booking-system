available_seats = [1, 2, 3, 4, 5, 6]

print("Available seats:", available_seats)

seat = int(input("Enter seat number: "))

if seat in available_seats:
    available_seats.remove(seat)
    print("Seat booked successfully!")
else:
    print("Seat is not available.")
