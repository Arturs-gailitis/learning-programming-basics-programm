from pathlib import Path

from Database.codeExamples import getCodeExamplePath

def getCodeText(filename: str) -> str:

    """
        nodrošina, ka iegūst konkrētās eksperimentālās .txt faila pseidokodu
    """

    filePath = Path(getCodeExamplePath(filename))
    lines = []

    with open(filePath, "r", encoding="utf-8") as file:
        lines = file.readlines()

    code = ""

    for l in range(len(lines)):

        if l == 0:
            code = lines[l]
        else:
            code = code + "\n" + lines[l]

    return code

def getCodeVariableValue(filename: str, valueCount: int) -> list[str]:

    """
        iegūst nepieciešamos mainīgā vērtības priekš ekspermentālās daļas
    """

    filePath = Path(getCodeExamplePath(filename))
    
    lines = []
    correctLines = []
    correctValues = []

    with open(filePath, "r", encoding="utf-8") as file:
        lines = file.readlines()

    for line in lines:

        if valueCount == 1:

            if line.startswith("mainigais x ="):
                correctLines.append(line)

        elif valueCount == 2:

            if line.startswith("mainigais x =") or line.startswith("mainigais y ="):
                correctLines.append(line)

        else:

            if line.startswith("mainigais x =") or line.startswith("mainigais y =") or line.startswith("mainigais z ="):
                correctLines.append(line)

    for line in correctLines:

        line = str(line)

        if line.startswith("mainigais x =") or line.startswith("mainigais y ="):
            correctValues.append(line.split("=")[1])
        else:
            correctValues.append(line.split("x")[1].split("y")[0].strip())

    return correctValues

def changeExperimentalCode(newValues: list[str], code: list[str]) -> list[str]:

    """
        nomaina vērtības ekspermentālās daļas kodam
    """

    valueCount = len(newValues)

    changedIndex = []
    changedCodeLines = []

    for index, c in enumerate(code):

        if valueCount == 1:

            if c.startswith("mainigais x ="):
                changedIndex.append(index)
                changedCodeLines.append("mainigais x = " + newValues[0])

        elif valueCount == 2:

            if c.startswith("mainigais x ="):
                changedIndex.append(index)
                changedCodeLines.append("mainigais x = " + newValues[0])

            elif c.startswith("mainigais y ="):
                changedIndex.append(index)
                changedCodeLines.append("mainigais y = " + newValues[1])

        else:

            if c.startswith("mainigais x ="):
                changedIndex.append(index)
                changedCodeLines.append("mainigais x = " + newValues[0])

            elif c.startswith("mainigais y ="):
                changedIndex.append(index)
                changedCodeLines.append("mainigais y = " + newValues[1])

            elif c.startswith("mainigais z ="):
                changedIndex.append(index)

    for i in range(len(changedIndex)):

        if i <= 1:

            index = changedIndex[i]
            changedCode = changedCodeLines[i]

            code[index] = changedCode

        else:

            index = int(changedIndex[i])
            line = code[index]

            replacableValue = line.split("x")[1].split("y")[0].strip()
            newLine = line.replace(replacableValue, newValues[2], count=1)

            code[index] = newLine

    return code