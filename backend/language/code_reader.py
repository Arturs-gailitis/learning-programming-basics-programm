from shlex import split
from re import findall
from typing import Any
from pathlib import Path
from threading import Event

from process.variables import variables, isListElement
from process.math import math
from process.comparison import compare
from process.ifBlock import checkOperations, checkBlockStatuss, ifElseBlock, closeNotFinishedIfBlocks, getIfBlockInformation, removeLocalVariables
from process.createdFunctions import createFunction, startingFunction
from process.functions import printing, getListSize, addElementInList, removeElementInList
from process.forCycle import *
from process.whileCycle import *

MATH_OPERATORS = ["*", "/", "+", "-", "atlikums"]
COMPARISON_OPERATORS = ["un", "vai", "vienads", "nevienads", "lielaks", "mazaks", "vismaz", "neparsniedz"]

variable = {}
functions = []
printedResult = []
error = {
    "errorStatuss": False,
    "errorIndex": 0
}

def readCode(codeLines: list[str], stopSignal: Event, cycleTime = 0, cycleStart = 0, cycleEnd = 0, special = False) -> None | str | tuple [str, Any]:

    """
    apstrādā latviskotā pseudokoda rindas
    """

    # skatās cik pašlaik ir atvērtas ja zari
    openedIfBlocks = len(getIfBlockInformation())

    index, endIndex = 0, 0

    # iegūst beidzamo indeksu skatoties vai to palaiž vienkārši visu kodu vai arī kā ciklu
    if cycleTime == 0 and special == False:

        endIndex = len(codeLines)

    elif cycleTime > 0 or special == True :
        index = cycleStart
        endIndex = cycleEnd

    while index < endIndex:

        # pārtrauks darbību, ja iepriekš tika ieslēgts koda stop signāls
        if stopSignal.is_set():
            clearData()
            break

        error["errorIndex"] = index

        line = codeLines[index]

        if line.strip() == "":
            index = index + 1
            continue
        else:
            line = line.strip()

        # tiek izpildīts iebūvētais izmers()
        line = getListSize(line, variable)

        # tiek izpildīts iebūvētais printet()
        if line.startswith("printet("):

            if checkBlockStatuss():
                printing(line, variable, printedResult)

            index = index + 1
            continue

        # skatās vai sākas ja, citādi ja, citādi vai beigas
        ifBlockLine = ifElseBlock(line, variable, MATH_OPERATORS, COMPARISON_OPERATORS)
            
        if ifBlockLine == True:
            index = index + 1
            continue
            
        ifBlockActive = checkBlockStatuss()
                    
        # nostrādā ja konkrētais bloks ir atzīmēts, ka to nelasa jo nosacījums neatbilst
        if ifBlockActive == False:
            index = index + 1
            continue

        # tiek izpildīts iebūvētais ielikt()
        if line.startswith("ielikt"):
            addElementInList(line, variable)
            index = index + 1
            continue

        # tiek izpildīts iebūvētais izmest()
        if line.startswith("izmest"):
            removeElementInList(line, variable)
            index = index + 1
            continue

        lineObjects = split(line, posix=False)

        # atrod cikla : simbolu
        regexFind = findall(r'\d+|:', lineObjects[-1])

        # tiek pārbaudīts vai tas ir for cikls
        if lineObjects[0] == "cikls" and ":" in regexFind:

            savedVariables = list(variable.keys())

            cycleEndIndex = findCycleEnd(codeLines, index)
            startValue, forCycleTime = findForCycleRepeatTime(line, variable)

            for cycleTime in range(forCycleTime):

                iterationValue = startValue + cycleTime

                getIteration(lineObjects, variable, iterationValue)

                # iterē no jauna konkrēto ciklu
                keyword = readCode(codeLines, stopSignal, cycleTime=forCycleTime, cycleStart=index + 1, cycleEnd=cycleEndIndex)

                if stopSignal.is_set():
                    break

                if keyword == "nakamais":
                    continue
                elif keyword == "beidz":
                    break
                elif isinstance(keyword, tuple) and keyword[0] == "atgriezt":

                    iteration = getIteration(lineObjects, variable, value=True)
                    variable.pop(iteration)

                    removeLocalVariables(variable, savedVariables)

                    return keyword

            iteration = getIteration(lineObjects, variable, value=True)
            variable.pop(iteration)

            removeLocalVariables(variable, savedVariables)

            index = cycleEndIndex + 1
            continue

        # tiek pārbaudīts vai tas ir while cikls
        if lineObjects[0] == "kamer" and lineObjects[-1] == "tad":

            whileSavedVariables = list(variable.keys())

            startLoopIndex = index
            endLoopIndex = findCycleEnd(codeLines, startLoopIndex)

            while True:

                if checkWhileCondition(codeLines, startLoopIndex, variable, MATH_OPERATORS, COMPARISON_OPERATORS) == False:
                    break

                # iterē no jauna konkrēto kamēr ciklu
                keyword = readCode(codeLines, stopSignal, cycleStart=startLoopIndex + 1, cycleEnd=endLoopIndex, special=True)

                if stopSignal.is_set():
                    break
                
                if keyword == "nakamais":
                    continue
                elif keyword == "beidz":
                    break
                elif isinstance(keyword, tuple) and keyword[0] == "atgriezt":

                    removeLocalVariables(variable, whileSavedVariables)
                    
                    return keyword

            removeLocalVariables(variable, whileSavedVariables)

            index = endLoopIndex + 1
            continue

        functionName = ""

        # skatās vai nav izsaukta pašī izveidota funkcija
        if "(" in line:
        
            for obj in lineObjects:

                # izņem no funkciju nosaukuma parametru dsaļu
                object = obj.split("(")[0]

                if any(object == name["functionName"] for name in functions):
                    functionName = object
                    break

        if functionName != "":

            functionSavedVariables = list(variable.keys())

            # iegūst nepieciešamo info par funkciju
            start, end, functionReturn = startingFunction(functionName, functions, line, MATH_OPERATORS, variable)

            keyword, result = None, None

            # izpilda konkrēto funkcijas koda daļu
            if functionReturn == True:
                keyword, result = readCode(codeLines, stopSignal, cycleStart=start, cycleEnd=end, special=True)
            else:
                readCode(codeLines, stopSignal, cycleStart=start, cycleEnd=end, special=True)

            removeLocalVariables(variable, functionSavedVariables)

            if keyword == "atgriezt" and result != None:

                if "=" in lineObjects:

                    if lineObjects[0] == "mainigais":
                        variable[lineObjects[1]] = result
                    else:
                        variable[lineObjects[0]] = result

            index = index + 1
            continue

        # darbojās ar nakamais, beidz un atgriezt atslēgvārdiem koda blokos
        if cycleTime > 0 or special == True:
            if lineObjects[0] == "nakamais":
                closeNotFinishedIfBlocks(openedIfBlocks, variable)
                return "nakamais"
            elif lineObjects[0] == "beidz":
                closeNotFinishedIfBlocks(openedIfBlocks, variable)
                return "beidz"
            elif lineObjects[0] == "atgriezt":
                closeNotFinishedIfBlocks(openedIfBlocks, variable)

                if len(lineObjects) == 1:
                    return "atgriezt", None

                returnValue = lineObjects[1]

                if returnValue in variable:
                    return "atgriezt", variable[returnValue]
                elif returnValue == "patiess":
                    return "atgriezt", True
                elif returnValue == "nepatiess":
                    return "atgriezt", False
                elif returnValue.startswith('"'):
                    return "atgriezt", str(returnValue)

                try:
                    return "atgriezt", int(returnValue)
                except ValueError:
                    return "atgriezt", float(returnValue)
    
        hasMathSimbols, hasComparisonSimbols = checkOperations(lineObjects, MATH_OPERATORS, COMPARISON_OPERATORS)
            
        # darbojās ja rindā vienlaicīgi ir matemātiskās un loģiskās darbības 
        if hasMathSimbols == True and hasComparisonSimbols == True:
    
            changedLine = math(line, variable, returnLine=True)
            compare(changedLine, variable, COMPARISON_OPERATORS)
            index = index + 1
            continue
            
        # darbojās ja rindā ir tikai matemātiskās darbības
        elif hasMathSimbols == True and hasComparisonSimbols == False:
    
            math(line, variable)
            index = index + 1
            continue
            
        # darbojās ja rindā ir tikai loģiskās darbības
        elif hasMathSimbols == False and hasComparisonSimbols == True:
                
            compare(line, variable, COMPARISON_OPERATORS)
            index = index + 1
            continue
    
        first_word = lineObjects[0]

        # darbojās ja vajag izveidot jaunu mainīgo, nomainīt vērtības mainīgajiem
        if first_word == "mainigais" or first_word in variable or isListElement(first_word, variable):
            variables(line, variable)
            index = index + 1
            continue
        
        # darbojās ja tiek nodefinēta izveidotā funkcija 
        elif first_word == "funkcija" or (first_word == "atgriezta" and lineObjects[1] == "funkcija"):
            functionEnd = createFunction(functions, line, codeLines, index)
            index = functionEnd + 1
            continue

        raise Exception()

def readFile(stopSignal: Event, testfile = False) -> None:

    """
    nolasa visas koda rindas un aizsūta tās apstrādei
    """
    filepath = ''

    # izvēlās kādu txt failu izmantos
    if testfile == True:
        filepath = getCodeFilePath("code.txt")
    else:
        filepath = getCodeFilePath("realCode.txt")

    clearData()

    error["errorStatuss"] = False
    error["errorIndex"] = 0
        
    # atver latviskoto koda failu lasīšanas režīmā
    with open(filepath, "r", encoding="utf-8") as file:

        # izlasa visas rindas
        lines = file.readlines()

        try:
            readCode(lines, stopSignal)
        except:
            error["errorStatuss"] = True

def getPrintedResult() -> list:

    """
        var iegūt globālo printējamo rezultātu
    """
    return printedResult

def getError() -> dict[str, bool | int]:
    
    """
        var iegūt globālo error kļūdas struktūru
    """
    return error

def getCodeFilePath(fileName: str) -> Path:

    """
        iegūst teksta faila atrašanās ceļu
    """
    # no konkrētā code_reader.py faila iegūst absalūto ceļu pirms /backend
    fileMap = Path(__file__).resolve().parent.parent.parent

    # ieliek absalūtā ceļā temp/.txt 
    file = fileMap / "temp" / fileName

    return file

def getErrorLine(lineNumber: int) -> str:
    
    """
        iegūst konkrēto kļūdaino rindu
    """

    path = getCodeFilePath("realCode.txt")

    with open(path, "r", encoding="utf-8") as file:

        lines = file.readlines()

        errorLine = lines[lineNumber]

    return errorLine


def createVariableInfo() -> dict[str, list[Any]]:

    """
        iegūst informāciju par katru mainīgo
    """

    variableInfo = {}

    for key, value in variable.items():

        dataType = " "

        if isinstance(value, bool):
            dataType = "loģiskais"
        elif isinstance(value, int):
            dataType = "vesels skaitlis"
        elif isinstance(value, float):
            dataType = "daļskaitlis"
        elif isinstance(value, str):
            dataType = "teksts"
        elif isinstance(value, list):
            dataType = "saraksts"

        variableInfo[key] = [value, dataType]

    return variableInfo

def clearData() -> None:
    """
        izdzēš pseidokoda globālos mainīgos
    """
    variable.clear()
    functions.clear()
    printedResult.clear()