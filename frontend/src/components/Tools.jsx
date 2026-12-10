import { useRef, useState } from 'react'

import startButtonLogo from '../assets/start-button.svg'
import cleanButtonLogo from '../assets/clean-button.svg'
import openFileButtonLogo from '../assets/open-file-button.svg'
import saveFileButtonLogo from '../assets/save-file-button.svg'
import tutorialButtonLogo from '../assets/tutorial-button.svg'
import stopButtonLogo from '../assets/stop-button.svg'

import { postCode, stopCode } from '../API/apiConnection'

import '../style/Tools.css'

function Tools({ text, setText, setCodeResult, setCodeData, setTutorialState, setErrorText}) {

    const fileInput = useRef(null)

    const [runSignal, setRunSignal] = useState(false)

    // nospiežot Start pogu aizsūta kodu un saņem tā rezultātu
    async function runCode() {

        setRunSignal(true)

        let APIResult = await postCode(text)

        setRunSignal(false)

        const time = 'Kopējais koda izpildes laiks ir ' + APIResult.time + ' sekundēs'

        const result = APIResult.result
        result.push(time)
        
        setCodeResult(result)
        setCodeData(APIResult.data)
        setErrorText(APIResult.error)
    }

    // nospiežot tiek apturēta python valodas darbība, izdzēsts koda teksts, resultāts un kļūdu ziņojums
    function clearText() {
        setText('')
        setCodeResult([''])
        setCodeData({})
        setErrorText('')
    }

    // iegūst kodu no .txt faila
    async function getCodeFromFile(event) {

        const userFile = event.target.files[0];

        try {
            
            // iegūst faila tekstu
            const code = await userFile.text();

            setText(code)

        } catch {
            return
        }
    }

    // nolādē pseidokodu .txt failā
    function saveCode() {

        // izveido teksta objektu un arī to lokālo adressi
        const blob = new Blob([text], { type: 'text/plain;charset=utf-8' })
        const localUrl = URL.createObjectURL(blob)

        // izveido šī faila linku un automātiski nospiež to
        const fileLink = document.createElement('a')
        fileLink.href = localUrl
        fileLink.download = 'fails.txt'
        fileLink.click()

        // atceļ lokālo linku
        URL.revokeObjectURL(localUrl)
    }

    // atceļ koda darbību
    async function stopRun() {

        await stopCode()

        setErrorText('')
        setCodeData({})
        setCodeResult([''])

        setRunSignal(false)
    }

    return (
        <main className='Tools'>
            <div className='ToolList'>
                {runSignal == false ? (
                    <button id='startButton' className='ToolButtons' onClick={runCode} title='Izpildīt kodu'>
                        <img src={startButtonLogo}></img>
                    </button>
                ) : (
                    <button id='stopButton' className='ToolButtons' onClick={stopRun} title='Pārtraukt kodu'>
                        <img src={stopButtonLogo}></img>
                    </button>
                )}
                <button id='cleanButton' className='ToolButtons' onClick={clearText} title='Sākt no jauna'>
                    <img src={cleanButtonLogo}></img>
                </button>
                <button id='gettingCodeButton' className='ToolButtons' onClick={() => fileInput.current.click()} title='Iegūt pseidokodu no .txt faila'>
                    <img src={openFileButtonLogo}/>
                </button>
                <button id='saveCodeButton' className='ToolButtons' onClick={saveCode} title='Saglabāt kodu'>
                    <img src={saveFileButtonLogo}/>
                </button>
                <button id='tutorialButton' className='ToolButtons' onClick={() => setTutorialState(true)} title='Skatīt instrukciju un uzdevumus'>
                    <img src={tutorialButtonLogo}/>
                </button>
            </div>
            <input className='fileInput' ref={fileInput} type='file' accept='.txt' onChange={getCodeFromFile}></input>
        </main>
    )
}

export default Tools