import sqlite3
from contextlib import closing


def book_trip(db_path, bookings):
    with closing(sqlite3.connect(db_path, autocommit=False)) as con:
        with con:
            for seat, name in bookings:
                con.execute(
                    "INSERT INTO tickets (seat, name) VALUES (?, ?)",
                    (seat, name)
                )


def prepare_database(db_path):
    with closing(sqlite3.connect(db_path, autocommit=False)) as con:
        with con:
            con.execute("DROP TABLE IF EXISTS tickets")
            con.execute("""
                CREATE TABLE tickets (
                    seat TEXT PRIMARY KEY,
                    name TEXT NOT NULL
                )
            """)
            con.execute(
                "INSERT INTO tickets VALUES (?, ?)",
                ("A1", "Капитан")
            )


def show_tickets(db_path):
    with closing(sqlite3.connect(db_path)) as con:
        return con.execute(
            "SELECT seat, name FROM tickets ORDER BY seat"
        ).fetchall()


prepare_database("ship.db")

book_trip("ship.db", [("A2", "Кот"), ("A3", "Робот")])

assert show_tickets("ship.db") == [
    ("A1", "Капитан"),
    ("A2", "Кот"),
    ("A3", "Робот")
]


prepare_database("ship.db")

try:
    book_trip("ship.db", [("A2", "Кот"), ("A1", "Пират")])
except sqlite3.IntegrityError:
    pass

assert show_tickets("ship.db") == [
    ("A1", "Капитан")
]


prepare_database("ship.db")

book_trip("ship.db", [])

assert show_tickets("ship.db") == [
    ("A1", "Капитан")
]


prepare_database("ship.db")

try:
    book_trip("ship.db", [("A2", "Кот"), ("A2", "Робот")])
except sqlite3.IntegrityError:
    pass

assert show_tickets("ship.db") == [
    ("A1", "Капитан")
]


prepare_database("ship.db")

try:
    book_trip("ship.db", [("A2", "Кот"), ("A3", None)])
except sqlite3.IntegrityError:
    pass

assert show_tickets("ship.db") == [
    ("A1", "Капитан")
]

print("Все проверки пройдены")