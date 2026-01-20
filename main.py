import datetime
from typing import List, Dict
import sqlite3
import getpass
import hashlib

class CocaColaTracker:
    """
    A class to manage user authentication and log entries for Coca Cola consumption.

    Attributes:
        db_name (str): The name of the SQLite database file.
        users (List[Dict]): A list of registered users with their hashed passwords.
    """

    def __init__(self, db_name: str):
        """
        Initializes the tracker with a given database name.

        Args:
            db_name (str): The name of the SQLite database file.
        """
        self.db_name = db_name
        self.users = []

    def register_user(self) -> None:
        """
        Prompts the user to enter their username and password, hashes the password,
        and stores it in the users list.

        Raises:
            ValueError: If the username already exists.
        """
        username = input("Enter your username: ")
        if any(user["username"] == username for user in self.users):
            raise ValueError("Username already exists.")
        password = getpass.getpass("Enter your password: ")
        hashed_password = hashlib.sha256(password.encode()).hexdigest()
        self.users.append({"username": username, "password": hashed_password})

    def login(self) -> bool:
        """
        Prompts the user to enter their username and password, checks if it matches
        a stored hash, and returns True if successful.

        Returns:
            bool: Whether the login was successful.
        """
        username = input("Enter your username: ")
        password = getpass.getpass("Enter your password: ")
        for user in self.users:
            if user["username"] == username and user["password"] == hashlib.sha256(password.encode()).hexdigest():
                return True
        return False

    def log_entry(self) -> None:
        """
        Prompts the user to enter the date, time, quantity, and type of Coca Cola consumed,
        and stores it in the database.
        """
        try:
            date = datetime.date.today().isoformat()
            time = datetime.datetime.now().isoformat()
            quantity = int(input("Enter the quantity consumed: "))
            type_ = input("Enter the type (e.g., Coke, Diet Coke): ")
            with sqlite3.connect(self.db_name) as conn:
                cursor = conn.cursor()
                cursor.execute("INSERT INTO log_entries (date, time, quantity, type) VALUES (?, ?, ?, ?)",
                               (date, time, quantity, type_))
                conn.commit()
        except sqlite3.Error as e:
            print(f"Error: {e}")

    def get_summary(self) -> Dict[str, int]:
        """
        Retrieves and returns a summary of daily/weekly/monthly consumption statistics.

        Returns:
            Dict[str, int]: A dictionary with the total quantity consumed for each period.
        """
        try:
            with sqlite3.connect(self.db_name) as conn:
                cursor = conn.cursor()
                cursor.execute("SELECT date, SUM(quantity) FROM log_entries GROUP BY date")
                rows = cursor.fetchall()
                summary = {}
                for row in rows:
                    date = row[0]
                    quantity = row[1]
                    if date not in summary:
                        summary[date] = 0
                    summary[date] += quantity
            return summary
        except sqlite3.Error as e:
            print(f"Error: {e}")
            return {}

def main() -> None:
    """
    The entry point of the program.

    Creates a CocaColaTracker instance, prompts the user to register or login,
    and then logs entries until the user chooses to exit.
    """
    tracker = CocaColaTracker("coca_cola.db")
    while True:
        print("\n1. Register")
        print("2. Login")
        print("3. Log Entry")
        print("4. Exit")
        choice = input("Choose an option: ")
        if choice == "1":
            tracker.register_user()
        elif choice == "2":
            if not tracker.login():
                print("Invalid username or password.")
        elif choice == "3":
            tracker.log_entry()
        elif choice == "4":
            break
        else:
            print("Invalid option.")

if __name__ == "__main__":
    main()