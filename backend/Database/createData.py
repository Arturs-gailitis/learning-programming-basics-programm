from sqlite3 import connect
from argon2 import PasswordHasher

from userInformation import getDatabasePath

def createUserTable(username: str, email: str, password: str):

    """
        izveido lietotāja datubāzes tabulu un arī pievieno testa ierakstu
    """

    connction = connect(getDatabasePath("database.sqlite"))

    cursor = connction.cursor()

    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL UNIQUE,
            email TEXT NOT NULL,
            password TEXT NOT NULL
            )
        """
    )

    connction.commit()

    hashing = PasswordHasher()

    hashedPassword = hashing.hash(password)

    cursor.execute("INSERT INTO users (username, email, password) VALUES (?, ?, ?)", (username, email, hashedPassword))

    connction.commit()

    connction.close()

createUserTable("arturio", "testing@gmail.com", "ForTesting")