from sqlite3 import connect, Connection, Cursor
from pathlib import Path
from argon2 import PasswordHasher

def getDatabasePath(name: str) -> Path:

    """
        iegūst datubāžu atrašanās ceļu
    """

    fileMap = Path(__file__).resolve().parent.parent.parent

    file = fileMap / "Data" / name

    return file

def createConnectionAndCursor() -> tuple[Connection, Cursor]:

    """
        izveido priekš datubāzes savienojumu un kursoru
    """

    connection = connect(getDatabasePath("database.sqlite"))

    # maina datubāžu iestatījumu
    connection.execute("PRAGMA foreign_keys = ON")
    
    cursor = connection.cursor()

    return connection, cursor

def verifyUser(usernameOrEmail: str, password: str) -> tuple[int, bool]:

    """
        verificē vai ir tāds izveidots lietotājs
    """

    encription = PasswordHasher()

    connection, cursor = createConnectionAndCursor()

    cursor.execute(
        "SELECT * FROM users WHERE username = ? OR email = ?", (usernameOrEmail, usernameOrEmail)
    )

    foundUser = cursor.fetchone()
    connection.close()

    if foundUser is not None:

        hashedPassword = foundUser[3] 

        passwordsMatch = False

        # pārbauda vai ir vienāda parole
        try:
            passwordsMatch = encription.verify(hashedPassword, password)
            return 1, passwordsMatch
        except :
            passwordsMatch = False
            return 1, False
        
    else:
        return 0, False

def createUserInfo(username: str, email: str, password: str) -> tuple[bool, str]:

    """
        izveido jaunu lietotāja ierakstu
    """

    connection, cursor = createConnectionAndCursor()

    userExists = False
    errorMessage = ""

    cursor.execute(
        "SELECT * FROM users WHERE username = ?", (username,)
    )

    firstResult = cursor.fetchone()

    if firstResult is not None:

        userExists = True
        errorMessage = "Lietotājs ar tādu lietotāja vārdu eksistē."


    cursor.execute(
        "SELECT * FROM users WHERE email = ?", (email,)
    )
    
    secondResult = cursor.fetchone()

    if secondResult is not None and userExists == False:

        userExists = True
        errorMessage = "Lietotājs ar tādu epastu eksistē."

    if userExists != True:

        encript = PasswordHasher()
        hashedPassword = encript.hash(password)

        cursor.execute(
            "INSERT INTO users (username, email, password) VALUES (?, ?, ?)", (username, email, hashedPassword)
        )

        connection.commit()
        connection.close()

        return True, ""

    else :

        return False, errorMessage