from argon2 import PasswordHasher

from Database.codeExamples import getCodeExamplePath
from Database.userInformation import createConnectionAndCursor

def createUserTable(username: str, email: str, password: str) -> None:

    """
        izveido lietotāja datubāzes tabulu un arī pievieno testa ierakstu
    """

    connction, cursor = createConnectionAndCursor()

    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL UNIQUE,
            email TEXT NOT NULL UNIQUE,
            password TEXT NOT NULL
            )
        """
    )

    connction.commit()

    # priekš paroļu noslēpšamas
    hashing = PasswordHasher()

    # pārvērš paroli par nesaprotamu simbolu virkni
    hashedPassword = hashing.hash(password)

    cursor.execute("INSERT INTO users (username, email, password) VALUES (?, ?, ?)", (username, email, hashedPassword))

    connction.commit()

    connction.close()

def createSectionInfo() -> None:

    """
        izveido pamācību sekcijas datubāzes tabulu un arī ieliek ierakstus
    """

    connection, cursor = createConnectionAndCursor()
    
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS section (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            sectionTitle TEXT NOT NULL
            )
        """
    )

    connection.commit()

    sectionTitle = [
        'Mainīgie un printēšana',
        'Matemātiskās operācijas',
        'Loģiskās operācijas',
        'Salīdzināšanas bloki',
        'Atkārtošanas bloks ar zināmu robežu',
        'Atkārtošanas bloks ar nezināmu robežu',
        'Funkciju definēšana un izmantošana',
        'Darbošanās ar masīvu'
    ]

    for index in range(len(sectionTitle)):
        cursor.execute("INSERT INTO section (sectionTitle) VALUES (?)", (sectionTitle[index],))

    connection.commit()
    connection.close()

def createCodeExampleInfo() -> None:

    """
        izveido pamācībai eksperimentālo kodu datubāzes tabulu un arī ieliek ierakstus
    """

    connection, cursor = createConnectionAndCursor()

    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS examples (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            section INTEGER NOT NULL,
            variables INTEGER NOT NULL CHECK (variables >= 1),
            file TEXT NOT NULL,

            FOREIGN KEY (section) REFERENCES section(id)
            )
        """
    )

    connection.commit()

    fileNames = []

    for file in getCodeExamplePath():
        fileNames.append(file.name)

    for file in fileNames:

        match file:
            case "array.txt":
                cursor.execute("INSERT INTO examples (section, variables, file) VALUES (?, ?, ?)", (8, 2, file))
                continue
            case "arrayFunctions.txt":
                cursor.execute("INSERT INTO examples (section, variables, file) VALUES (?, ?, ?)", (8, 2, file))
                continue
            case "comparison.txt":
                cursor.execute("INSERT INTO examples (section, variables, file) VALUES (?, ?, ?)", (3, 3, file))
                continue
            case "concatination.txt":
                cursor.execute("INSERT INTO examples (section, variables, file) VALUES (?, ?, ?)", (2, 2, file))
                continue
            case "forCycle.txt":
                cursor.execute("INSERT INTO examples (section, variables, file) VALUES (?, ?, ?)", (5, 2, file))
                continue
            case "forCycleBreak.txt":
                cursor.execute("INSERT INTO examples (section, variables, file) VALUES (?, ?, ?)", (5, 2, file))
                continue
            case "forCycleContinue.txt":
                cursor.execute("INSERT INTO examples (section, variables, file) VALUES (?, ?, ?)", (5, 2, file))
                continue
            case "function.txt":
                cursor.execute("INSERT INTO examples (section, variables, file) VALUES (?, ?, ?)", (7, 2, file))
                continue
            case "ifBlock.txt":
                cursor.execute("INSERT INTO examples (section, variables, file) VALUES (?, ?, ?)", (4, 1, file))
                continue
            case "logical.txt":
                cursor.execute("INSERT INTO examples (section, variables, file) VALUES (?, ?, ?)", (3, 3, file))
                continue
            case "math.txt":
                cursor.execute("INSERT INTO examples (section, variables, file) VALUES (?, ?, ?)", (2, 3, file))
                continue
            case "modulo.txt":
                cursor.execute("INSERT INTO examples (section, variables, file) VALUES (?, ?, ?)", (2, 2, file))
                continue
            case "nestedIf.txt":
                cursor.execute("INSERT INTO examples (section, variables, file) VALUES (?, ?, ?)", (4, 2, file))
                continue
            case "returnFunction.txt":
                cursor.execute("INSERT INTO examples (section, variables, file) VALUES (?, ?, ?)", (7, 1, file))
                continue
            case "variable.txt":
                cursor.execute("INSERT INTO examples (section, variables, file) VALUES (?, ?, ?)", (1, 1, file))
                continue
            case "whileCycle.txt":
                cursor.execute("INSERT INTO examples (section, variables, file) VALUES (?, ?, ?)", (6, 2, file))
                continue

    connection.commit()
    connection.close()

createUserTable("arturio", "testing@gmail.com", "ForTesting")
createSectionInfo()
createCodeExampleInfo()