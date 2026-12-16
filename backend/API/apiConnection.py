from language.code_reader import readFile, getPrintedResult, createVariableInfo, getError, getErrorLine
from language.codeWritter import writeCode, deleteCode
from Database.userInformation import verifyUser, createUserInfo

from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from typing import Any
from time import perf_counter
from threading import Event

# nodefinē kā ir jāizskatās no frontend izsauktās resursi
class RequestedCode(BaseModel):
    text: str

class VerifyUser(BaseModel):
    usernameOrEmail: str
    password: str

class CreateUser(BaseModel):
    username: str
    email: str
    password: str

def main() -> FastAPI:

    """
        programmas backend API avots
    """

    # izveido FastAPI objektu
    mainAPI = FastAPI()

    # lai sazinātos ar frontend ir nepieciešama atļauja
    mainAPI.add_middleware(CORSMiddleware, allow_origins=["http://localhost:5173"], allow_credentials=True, allow_methods=["*"], allow_headers=["*"])

    # izveido koda atcelšanas signālu
    stopSignal = Event()

    @mainAPI.post("/code")
    def gettingSimpleCode(request: RequestedCode) -> dict[str, Any]:

        """
            strādā kad no frontend tiek izsaukts parastā režīmā koda teksts
        """

        # tiek iegūts sākuma laiks priekš kopējā laika iegūšanas
        startTime = perf_counter()

        # restartē koda signālu
        stopSignal.clear()

        code = request.text

        writeCode(code)

        readFile(stopSignal)

        error = getError()
        errorMessage = ""

        if error["errorStatuss"] == True:

            errorMessage = str(error["errorIndex"] + 1) + ". rinda ir uzrakstīta nepareizi. Sāc skatīties šeit: " + getErrorLine(error["errorIndex"]).strip()

        result = getPrintedResult()

        variableInfo = createVariableInfo()

        deleteCode()

        endTime = perf_counter()

        finishTime = round(endTime - startTime, 4) 

        return {
            "result": result,
            "data": variableInfo,
            "error": errorMessage,
            "time": finishTime
        }

    @mainAPI.post("/endRun")
    def stopCode() -> None:
        """
            automātiski ieslēgs koda atcelšanas signālu
        """

        stopSignal.set()

    @mainAPI.post("/verifyUser")
    def verify(request: VerifyUser) -> dict[str, bool | list[str]]:

        """
            nostrādās, ja no frontend atsūtīs lietotāja verifikācijas pieprasījumu
        """

        userInformation = request.usernameOrEmail
        password = request.password

        resultSet = verifyUser(userInformation, password)

        errorMessages = []

        usernameAndEmailError = "Nav pareizs lietotājvārds vai epasts."
        passwordError = "Nav pareiza parole."
        tryAgainMessage = "Pamēģini vēlreiz."

        if resultSet[0] == 0 and resultSet[1] == False:

            errorMessages.append(usernameAndEmailError)
            errorMessages.append(tryAgainMessage)

        elif resultSet[0] == 1 and resultSet[1] == False:
            
            errorMessages.append(passwordError)
            errorMessages.append(tryAgainMessage)

        return {
            "result": resultSet[1],
            "errorMessage": errorMessages
        }

    @mainAPI.post("/createUser")
    def createUser(request: CreateUser) -> dict[str, bool | list[str]]:

        """
            nostrādā, ja tiek veidots jauns lietotāja konts
        """

        username = request.username
        email = request.email
        password = request.password

        resultStatuss, errorMessage = createUserInfo(username, email, password)

        errorMessages = [errorMessage]

        if resultStatuss == False:
            errorMessages.append("Pameiģini vēlreiz.")

        return {
            "result": resultStatuss,
            "errorMessage": errorMessages
        }

    return mainAPI

mainAPI = main()