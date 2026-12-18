from pathlib import Path
from typing import Any

from Database.userInformation import createConnectionAndCursor

def getCodeExamplePath(fileName = "") -> list[Path] | Path:

    """
        iegūst vai nu visas eksperimentālās koda failu ceļus vai ari konkrētu ceļu
    """    

    fileMap = Path(__file__).resolve().parent.parent.parent
    
    if fileName.strip() == "":

        files = fileMap / "Data" / "codeExamples"

        fileNames = []

        for file in files.iterdir():
            fileNames.append(file)

        return fileNames
    
    else:

        file = fileMap / "Data" / "codeExamples" / fileName
        
        return file

def getSectionExampleInfo(section: str) -> list[Any]:

    """
        iegūst konkrētās sekcijas visu eksperimentālo koda ierakstus
    """

    conncetion, cursor = createConnectionAndCursor()

    cursor.execute(
        "SELECT * FROM section WHERE sectionTitle = ?", (section,)
    )

    sectionInfo = cursor.fetchone()

    sectionID = int(sectionInfo[0])

    cursor.execute(
        "SELECT * FROM examples WHERE section = ?", (sectionID,)
    )

    examples = cursor.fetchall()

    conncetion.close()

    return examples