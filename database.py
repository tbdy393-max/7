import sqlite3


class Database:
    def __init__(self, filename='Contacts.db'):
        self.con = sqlite3.connect(filename)

    def contact_exists(self, phone):
        return self.get_contact(phone) is not None

    def get_contact(self, phone):
        cur = self.con.execute('SELECT first_name, last_name, phone, age, height FROM Contacts WHERE phone = ?', (phone,))
        return cur.fetchone()

    def add_contact(self, first_name, last_name, phone, age=None, height=None):
        if self.contact_exists(phone):
            return False
        with self.con:
            self.con.execute('INSERT INTO Contacts (first_name, last_name, phone, age, height) VALUES (?, ?, ?, ?, ?)',
                             (first_name, last_name, phone, age, height))
        return True

    def update_contact(self, phone, first_name, last_name, age=None, height=None):
        if not self.contact_exists(phone):
            return False
        with self.con:
            self.con.execute('UPDATE Contacts SET first_name = ?, last_name = ?, age = ?, height = ? WHERE phone = ?',
                             (first_name, last_name, age, height, phone))
        return True

    def close(self):
        self.con.close()
