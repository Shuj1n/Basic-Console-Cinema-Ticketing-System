import os

print("******** RJJ CINEMA ********")
print("***** CINEMA TICKETING *****\n")

# Movie list
movies = ["Movie1", "Movie2", "Movie3", "Reset Seats in Cinema 1", "Reset Seats in Cinema 2"]
for i, m in enumerate(movies, start=1):
    print(f"{i}. {m}")
choose = int(input("\nEnter your chosen movie (1-3): "))


# File Handling for Save and Reset Seats 
def get_file_name(movie):
    return f"{movie}_seats.txt"


def load_seats(movie):
    file = get_file_name(movie)
    if not os.path.exists(file):
        return []
    with open(file, "r") as f:
        return [line.strip() for line in f.readlines()]


def save_seat(movie, seat):
    with open(get_file_name(movie), "a") as f:
        f.write(f"{seat}\n")


def reset_seats(movie):
    file = get_file_name(movie)
    if os.path.exists(file):
        os.remove(file)
        print(f"Seats for {movie} have been reset!\n")


# Seat Functions
def create_seats():
    rows = ["A","B","C","D","E","F","G","H","I","J"]
    cols = 10
    seats = {r: [" V"] * cols for r in rows}
    return rows, cols, seats


def display_seats(rows, cols, seats):
    print("\n CINEMA SEATING CHART")
    print("    " + " ".join([str(i).rjust(2) for i in range(1, cols + 1)]))
    for r in rows:
        print(f"{r} : " + " ".join(seats[r]))


def mark_taken_seats(seats, taken_list):
    for t in taken_list:
        row, num = t[0], int(t[1:])
        if row in seats and 1 <= num <= len(seats[row]):
            seats[row][num - 1] = " O"  # mark as Occupied


def all_seats_full(seats):
    # Return True if no seat has "V"
    for row in seats.values():
        if " V" in row:
            return False
    return True


def select_seats(rows, cols, seats, quantity, movie, taken):
    while True:
        if all_seats_full(seats):
            print(f"\n All seats for {movie} are already occupied!")
            reset = input("Do you want to reset seats? (yes/no): ").lower()
            if reset == "yes":
                reset_seats(movie)
                taken.clear()
                rows, cols, seats = create_seats()
                display_seats(rows, cols, seats)
            else:
                print("No seats available. Exiting...")
                return []

        row_choice = input("\nEnter seat letter (A-J): ").upper()
        seat_nums = input("Enter seat numbers (1-10) separated by space: ").split()

        if len(seat_nums) != quantity:
            print(f"\nYou entered {len(seat_nums)} seat(s) but bought {quantity} ticket(s). Try again.")
            continue

        if row_choice not in seats:
            print("Invalid row! Try again.")
            continue

        selected = [f"{row_choice}{num}" for num in seat_nums]
        duplicate = [s for s in selected if s in taken]

        if duplicate:
            print(f" Seat(s) {', '.join(duplicate)} are already taken! Please choose another.")
            continue

        for n in seat_nums:
            if n.isdigit():
                n = int(n)
                if 1 <= n <= cols:
                    seats[row_choice][n - 1] = " O"
                else:
                    print(f" Seat {n} is out of range (1-10).")
                    break

        display_seats(rows, cols, seats)

        # Save to file
        for s in selected:
            save_seat(movie, s)
        print(f" Seats {', '.join(selected)} booked successfully!\n")
        return selected


def print_receipt(movie, price, quantity, total, seats_selected, payment, change):
    print("\n ***** RJJ CINEMA RECEIPT *****")
    print(f"Movie: {movie}")
    print(f"Ticket Price: P{price:.2f}")
    print(f"Quantity: {quantity}")
    print(f"Selected Seats: {', '.join(seats_selected)}")
    print(f"Total Payment: P{total:.2f}")
    print(f"Your Payment: P{payment:.2f}")
    print(f"Your Change: P{change:.2f}")
    print("Thank you for watching at RJJ CINEMA!\n")


def get_valid_payment(total):
    while True:
        payment = int(input("Enter the Payment: "))
        if payment < total:
            print(f" Insufficient payment! You need at least P{total:.2f}. Please try again.")
        else:
            return payment


# === Cinema Function ===
def Cinema(movie, price):
    print(f"\n***** {movie.upper()} *****")
    print(f"Movie name: {movie}")
    quantity = int(input("Enter quantity: "))
    total = price * quantity
    payment = get_valid_payment(total)
    change = payment - total

    print(f"\nPrice per Ticket: P{price:.2f}")
    print(f"Total Payment: P{total:.2f}")
    print(f"Your Change: P{change:.2f}")

    rows, cols, seats = create_seats()
    taken = load_seats(movie)
    mark_taken_seats(seats, taken)
    display_seats(rows, cols, seats)
    chosen = select_seats(rows, cols, seats, quantity, movie, taken)

    if chosen:
        print_receipt(movie, price, quantity, total, chosen, payment, change)


# === Main ===
match choose:
    case 1:
        Cinema("Movie1", 250)
    case 2:
        Cinema("Movie2", 350)
    case 3:
        print("\n***** CINEMA 3 *****\nMovie3 - Coming Soon!")
    case 4:
        reset_seats("Movie1")
    case 5:
        reset_seats("Movie2")
    case _:
        print("Invalid choice. Please select 1-3.")
