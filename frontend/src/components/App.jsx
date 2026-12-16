import { useState } from 'react'

import Redector from './Redector.jsx'
import Tools from './Tools.jsx'
import Console from './Console.jsx'
import DataInfo from './DataInfo.jsx'
import Tutorial from './Tutorial.jsx'

import '../style/App.css'

function MainApp() {

  const [text, setText] = useState('')
  const [codeResult, setCodeResult] = useState([])
  const [codeData, setCodeData] = useState({})
  const [errorText, setErrorText] = useState('')

  const [tutorialState, setTutorialState] = useState(false)
  const [userValid, setUserValid] = useState(false)

  return (
    <main>
      {tutorialState == true ? (
        <Tutorial setTutorialState={setTutorialState} userValid={userValid} setUserValid={setUserValid} setText={setText} setCodeResult={setCodeResult} setCodeData={setCodeData} setErrorText={setErrorText}/>
      ) : (
      <>
        <Tools text={text} setText={setText} setCodeResult={setCodeResult} setCodeData={setCodeData} setTutorialState={setTutorialState} setErrorText={setErrorText}/>
        <div id='redactorDisplay'>
          <Redector text={text} setText={setText} />
          <DataInfo data={codeData} />
        </div>
        <Console codeResult={codeResult} errorText={errorText} />
      </>
      )}
    </main>
  )
}

export default MainApp