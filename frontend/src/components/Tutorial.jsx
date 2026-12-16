import { useState } from 'react'

import Variables from './tutorialSections/Variables.jsx'
import Math from './tutorialSections/Math.jsx'
import Logical from './tutorialSections/Logical.jsx'
import Comparison from './tutorialSections/Comparison.jsx'
import ForCycle from './tutorialSections/ForCycle.jsx'
import WhileCycle from './tutorialSections/WhileCycle.jsx'
import Function from './tutorialSections/Function.jsx'
import Array from './tutorialSections/Array.jsx'
import Login from './Login.jsx'
import Register from './Register.jsx'

import '../style/Tutorial.css'

function Tutorial({ setTutorialState, userValid, setUserValid, setText, setCodeResult, setCodeData, setErrorText }) {

    const [tutorialSection, setTutorialSection] = useState(0)
    const [userRegisterState, setRegisterState] = useState(false)

    const titles = [
        'Mainīgie un printēšana',
        'Matemātiskās operācijas',
        'Loģiskās operācijas',
        'Salīdzināšanas bloki',
        'Atkārtošanas bloks ar zināmu robežu',
        'Atkārtošanas bloks ar nezināmu robežu',
        'Funkciju definēšana un izmantošana',
        'Darbošanās ar masīvu'
    ]

    // funkcija, kas izveido pamācību saturā visas vajadzīgās pogas
    function createTutorialContentButtons() {

        const count = titles.length

        let contentaList = []

        for (let i = 0; i < count; i++) {

            contentaList.push(
                <button key={i} className='tutorialContentButton' onClick={() => setTutorialSection(i + 1)}>
                    {(i + 1) + ". " + titles[i]}
                </button>
            )
        }

        return contentaList
    }

    // nokopē koda piemēru un aizsūta lietotāju uz redektoru
    function copyCodeExcaple(code) {

        setCodeResult([])
        setCodeData([])
        setErrorText('')

        setText(code)
        setTutorialState(false)
    }

    // funkcija ar kuru ieliek uz ekrāna atbilstošo nodaļu
    function showTutorialSection(sectionNumber) {

        switch (sectionNumber) {

            case (1):
                return <Variables copyCodeExcaple={copyCodeExcaple}/>

            case (2):
                return <Math copyCodeExcaple={copyCodeExcaple}/>

            case (3):
                return <Logical copyCodeExcaple={copyCodeExcaple}/>

            case (4):
                return <Comparison copyCodeExcaple={copyCodeExcaple}/>
            
            case (5):
                return <ForCycle copyCodeExcaple={copyCodeExcaple}/>

            case (6):
                return <WhileCycle copyCodeExcaple={copyCodeExcaple}/>
            
            case (7):
                return <Function copyCodeExcaple={copyCodeExcaple}/>
            
            case (8):
                return <Array copyCodeExcaple={copyCodeExcaple}/>
        }
    }

    // nomaina titula virsrakstu atkarībā no situācijas
    function setTitleText() {

        if (userValid == false && userRegisterState == false) {
            return 'Pieslēgšanās'
        } else if (userValid == false && userRegisterState == true) {
            return 'Reģistrācija'
        } else if (tutorialSection == 0) {
            return 'Pamācības Satura Rādītājs'
        } else {
            return titles[tutorialSection - 1]
        }
    }

    // funkcija, kas maina pamācības sekcijas
    function switchTutorialSections() {

        if (userValid == false && userRegisterState == false) {
            return <Login setUserValid={setUserValid} setRegisterState={setRegisterState}/>
        } else if (userValid == false && userRegisterState == true) {
            return <Register setUserValid={setUserValid} setRegisterState={setRegisterState}/>
        } else if (tutorialSection == 0) {

            return (
                <div className='tutorialContent'>
                    <h2 id='content'>Saturs</h2>
                    <div className='tutorialContentButtons'>
                        {createTutorialContentButtons()}
                    </div>
                </div>
            )

        } else {
            return showTutorialSection(tutorialSection)
        }
    }

    return (
        <main className='Tutorial'>
            <div className='tutorialHeader'>
                <h1 id='tutorialTitle'>{setTitleText()}</h1>

                {tutorialSection == 0 ? (
                    <button className='exitButton' onClick={() => setTutorialState(false)}>Atgriezties</button>
                ) : (
                    <button className='exitButton' onClick={() => setTutorialSection(0)}>Atgriezties uz pamācības saturu</button>
                )}

            </div>

            {switchTutorialSections()}
        </main>
    )
}

export default Tutorial