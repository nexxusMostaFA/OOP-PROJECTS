import sqlite3

class Database():
    def __init__(self):
        self.connection = sqlite3.connect('wwe.db')
        self.create_table()

    def create_table(self):
        try:
            cursor = self.connection.cursor()
            cursor.execute('CREATE TABLE IF NOT EXISTS cairo (name TEXT, password TEXT, id_value TEXT, problem TEXT)')
            print('Table created successfully')
        except Exception as e:
            print(e)


    def insert(self, name, password, id_value, problem):
        try:
            cursor = self.connection.cursor()
            cursor.execute("INSERT INTO cairo (name, password, id_value, problem) VALUES (?, ?, ?, ?)",
                           (name, password, id_value, problem))
            self.connection.commit()
            print("Data inserted successfully!")  # Debug message
        except sqlite3.Error as e:
            print(f"An error occurred while inserting data: {e}")  # Print the error message for debugging
            raise Exception(f"An error occurred while inserting data: {e}")



    def check_user(self, name, password, id_value):
        try:
            cursor = self.connection.cursor()
            cursor.execute(
                'SELECT name, password, id_value FROM cairo WHERE name = ? AND password = ? AND id_value = ?',
                (name, password, id_value))
            result = cursor.fetchone()
            print(f"chek_user result: {result}")
            if result:
                return 3

            cursor.execute('SELECT name FROM cairo WHERE name = ?', (name,))
            if cursor.fetchone():
                cursor.execute('SELECT password FROM cairo WHERE password = ?', (password,))
                if cursor.fetchone():
                    return 2  # Name and password match, but not id_value
                else:
                    return 1  # Name matches, but password does not
            else:
                return 0  # No match found
        except sqlite3.Error as e:
            print(f"An error occurred while checking user: {e}")
            return -1  # Indicate an error occurred
        finally:
            self.connection.close()

