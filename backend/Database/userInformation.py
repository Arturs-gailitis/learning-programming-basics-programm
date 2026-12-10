from sqlite3 import connect
from pathlib import Path
from argon2 import PasswordHasher

def getDatabasePath(name: str) -> Path:

    """
        iegūst datubāžu atrašanās ceļu
    """

    fileMap = Path(__file__).resolve().parent.parent.parent

    file = fileMap / "Data" / name

    return file

def verifyUser(usernameOrEmail: str, password: str) -> tuple[int, bool]:

    """
        verificē vai ir tāds izveidots lietotājs
    """

    encription = PasswordHasher()

    connection = connect(getDatabasePath("database.sqlite"))
    cursor = connection.cursor()

    cursor.execute(
        "SELECT * FROM users WHERE username = ? OR email = ?", (usernameOrEmail, usernameOrEmail)
    )

    foundUser = cursor.fetchone()

    if foundUser is not None:

        hashedPassword = foundUser[3] 

        passwordsMatch = False

        try:
            passwordsMatch = encription.verify(hashedPassword, password)
            return 1, passwordsMatch
        except :
            passwordsMatch = False
            return 1, False
        
    else:
        return 0, False