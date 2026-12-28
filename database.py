import os
import sqlite3


class Database:
    def __init__(self, filename=None):
        if filename is None:
            base_dir = os.path.dirname(os.path.abspath(__file__))
            filename = os.path.join(base_dir, "contacts.db")
        self.db_path = filename
        self.con = sqlite3.connect(self.db_path)
        self.con.execute(
            """
            CREATE TABLE IF NOT EXISTS Contacts (
                id INTEGER PRIMARY KEY,
                first_name TEXT,
                last_name TEXT,
                phone TEXT,
                age INTEGER
            )
            """
        )
        self.con.commit()

    def contact_exists(self, phone):
        cur = self.con.execute(
            "SELECT 1 FROM Contacts WHERE phone = ?",
            (phone,),
        )
        return cur.fetchone() is not None

    def get_contact(self, phone):
        cur = self.con.execute(
            "SELECT id, first_name, last_name, phone, age FROM Contacts WHERE phone = ?",
            (phone,),
        )
        row = cur.fetchone()
        if row is None:
            return None
        return {
            "id": row[0],
            "first_name": row[1],
            "last_name": row[2],
            "phone": row[3],
            "age": row[4],
        }

    def add_contact(self, first_name, last_name, phone, age=None):
        if self.contact_exists(phone):
            return False
        with self.con:
            self.con.execute(
                "INSERT INTO Contacts (first_name, last_name, phone, age) VALUES (?, ?, ?, ?)",
                (first_name, last_name, phone, age),
            )
        return True

    def update_contact(self, phone, first_name, last_name, age=None):
        if not self.contact_exists(phone):
            return False
        with self.con:
            self.con.execute(
                "UPDATE Contacts SET first_name = ?, last_name = ?, age = ? WHERE phone = ?",
                (first_name, last_name, age, phone),
            )
        return True

    def delete_contact(self, phone):
        if not self.contact_exists(phone):
            return False
        with self.con:
            self.con.execute(
                "DELETE FROM Contacts WHERE phone = ?",
                (phone,),
            )
        return True

    def close(self):
        self.con.close()


if __name__ == "__main__":
    db = Database(":memory:")

    # Test non-existent contact
    assert db.contact_exists("050123456") is False
    assert db.get_contact("050123456") is None

    # Test adding with age
    assert db.add_contact("Dana", "Levi", "050123456", 28) is True
    assert db.contact_exists("050123456") is True
    contact = db.get_contact("050123456")
    assert contact["first_name"] == "Dana"
    assert contact["last_name"] == "Levi"
    assert contact["phone"] == "050123456"
    assert contact["age"] == 28

    # Test duplicate prevention
    assert db.add_contact("Other", "Name", "050123456", 40) is False
    assert db.get_contact("050123456")["first_name"] == "Dana"

    # Test adding without age (optional parameter)
    assert db.add_contact("Noam", "O'Brien", "052987654") is True
    noam = db.get_contact("052987654")
    assert noam["last_name"] == "O'Brien"
    assert noam["age"] is None

    # Test SQL injection safety
    assert db.get_contact("x' OR '1'='1") is None
    assert db.contact_exists("x' OR '1'='1") is False

    # Test updating existing and non-existent contact
    assert db.update_contact("050123456", "Dana", "Cohen", 29) is True
    updated = db.get_contact("050123456")
    assert updated["last_name"] == "Cohen"
    assert updated["age"] == 29
    assert db.update_contact("050123456", "Dana", "Cohen", None) is True
    assert db.get_contact("050123456")["age"] is None
    assert db.update_contact("000000000", "A", "B", 20) is False

    # Test deleting existing and non-existent contact
    assert db.delete_contact("050123456") is True
    assert db.contact_exists("050123456") is False
    assert db.delete_contact("050123456") is False

    db.close()
    print("All Database tests passed!")
