Python 3.12.6 (tags/v3.12.6:a4a2d2b, Sep  6 2024, 20:11:23) [MSC v.1940 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
import mysql.connector

# -----------------------------
# DATABASE CONNECTION
# -----------------------------
def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",     # your MySQL password
        database="movie_booking"
    )

# -----------------------------
# ADD MOVIE
# -----------------------------
def add_movie():
    title = input("Enter movie title: ")
    genre = input("Enter genre: ")
    duration = int(input("Enter duration (mins): "))

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("INSERT INTO movies (title, genre, duration) VALUES (%s, %s, %s)",
                (title, genre, duration))
    conn.commit()

    print("Movie added successfully!")

    # auto-create seats (10 seats example)
    movie_id = cur.lastrowid
    for i in range(1, 11):
        cur.execute("INSERT INTO seats (movie_id, seat_number) VALUES (%s, %s)",
                    (movie_id, f"S{i}"))
    conn.commit()

    cur.close()
    conn.close()


# -----------------------------
# VIEW MOVIE LIST
# -----------------------------
def view_movies():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT * FROM movies")
    movies = cur.fetchall()

    print("\n--- Movie List ---")
    for m in movies:
        print(f"ID: {m[0]}, Title: {m[1]}, Genre: {m[2]}, Duration: {m[3]} mins")

    cur.close()
    conn.close()


# -----------------------------
# BOOK TICKETS
# -----------------------------
def book_ticket():
    movie_id = int(input("Enter movie ID: "))

    conn = get_connection()
    cur = conn.cursor()

    # Show available seats
    cur.execute("SELECT seat_number FROM seats WHERE movie_id=%s AND is_booked=0", (movie_id,))
    seats = cur.fetchall()

    if not seats:
        print("No seats available!")
        return

    print("\nAvailable seats:")
    for s in seats:
        print(s[0], end=" ")
    print()

    seat = input("Choose seat: ")

    # Book seat
    cur.execute("UPDATE seats SET is_booked=1 WHERE movie_id=%s AND seat_number=%s AND is_booked=0",
                (movie_id, seat))
    conn.commit()

    if cur.rowcount > 0:
        cur.execute("INSERT INTO bookings (movie_id, seat_number) VALUES (%s, %s)",
                    (movie_id, seat))
        conn.commit()
        print("Ticket booked successfully!")
    else:
        print("Seat already booked!")

    cur.close()
    conn.close()


# -----------------------------
# CANCEL TICKET
# -----------------------------
def cancel_ticket():
    booking_id = int(input("Enter booking ID to cancel: "))

    conn = get_connection()
    cur = conn.cursor()

    # Get booking info
    cur.execute("SELECT movie_id, seat_number FROM bookings WHERE booking_id=%s", (booking_id,))
    booking = cur.fetchone()

    if not booking:
        print("Invalid booking ID!")
        return

    movie_id, seat = booking

    # Free the seat
    cur.execute("UPDATE seats SET is_booked=0 WHERE movie_id=%s AND seat_number=%s",
...                 (movie_id, seat))
...     conn.commit()
... 
...     # Delete booking record
...     cur.execute("DELETE FROM bookings WHERE booking_id=%s", (booking_id,))
...     conn.commit()
... 
...     print("Ticket cancelled successfully!")
... 
...     cur.close()
...     conn.close()
... 
... 
... # -----------------------------
... # MENU
... # -----------------------------
... def main():
...     while True:
...         print("\n===== Movie Ticket Booking System =====")
...         print("1. Add Movie")
...         print("2. View Movies")
...         print("3. Book Ticket")
...         print("4. Cancel Ticket")
...         print("5. Exit")
... 
...         ch = input("Enter option: ")
... 
...         if ch == "1":
...             add_movie()
...         elif ch == "2":
...             view_movies()
...         elif ch == "3":
...             book_ticket()
        elif ch == "4":
            cancel_ticket()
        elif ch == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid option!")

main()
