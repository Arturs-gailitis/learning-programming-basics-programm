from language.code_reader import readFile, getPrintedResult, createVariableInfo, getError, getErrorLine
from language.codeWritter import writeCode, deleteCode

from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from typing import Any
from time import perf_counter
from threading import Event

# nodefinē kā ir jāizskatās no frontend izsauktās resursi
class RequestedCode(BaseModel):
    text: str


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

    return mainAPI


mainAPI = main()