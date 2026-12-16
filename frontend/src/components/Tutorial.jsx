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

import '../style/Tutorial.css'

function Tutorial({ setTutorialState, userValid, setUserValid, setText, setCodeResult, setCodeData, setErrorText }) {

    const [tutorialSection, setTutorialSection] = useState(0)
    const [tutorialName, setTutorialName] = useState('')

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
                <button key={i} className='tutorialContentButton' onClick={() => changeTutorialSectionState(i + 1)}>
                    {(i + 1) + ". " + titles[i]}
                </button>
            )
        }

        return contentaList
    }

    // funkcija, kas nomaina virsrakstu un nodefinē pamācības sekcijas nummuru
    function changeTutorialSectionState(section) {

        switch (section) {

            case (0):
                setTutorialName("Pamācības Satura Rādītājs")
                setTutorialSection(0)
                break
            
            case (1):
                setTutorialName(titles[0])
                setTutorialSection(1)
                break

            case (2):
                setTutorialName(titles[1])
                setTutorialSection(2)
                break

            case (3):
                setTutorialName(titles[2])
                setTutorialSection(3)
                break

            case (4):
                setTutorialName(titles[3])
                setTutorialSection(4)
                break

            case (5):
                setTutorialName(titles[4])
                setTutorialSection(5)
                break

            case (6):
                setTutorialName(titles[5])
                setTutorialSection(6)
                break

            case (7):
                setTutorialName(titles[6])
                setTutorialSection(7)
                break

            case (8):
                setTutorialName(titles[7])
                setTutorialSection(8)
                break
        }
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
    function showTutorialSection (sectionNumber) {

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

        if (userValid == false) {
            return 'Pieslēgšanās'
        } else if (tutorialName == '') {
            return 'Pamācības Satura Rādītājs'
        } else {
            return tutorialName
        }
    }

    return (
        <main className='Tutorial'>
            <div className='tutorialHeader'>
                <h1 id='tutorialTitle'>{setTitleText()}</h1>

                {tutorialSection == 0 ? (
                    <button className='exitButton' onClick={() => setTutorialState(false)}>Atgriezties</button>
                ) : (
                    <button className='exitButton' onClick={() => changeTutorialSectionState(0)}>Atgriezties uz pamācības saturu</button>
                )}

            </div>

            {userValid == false ? (
                <Login setUserValid={setUserValid}/>
            ) : (
                tutorialSection == 0 ? (
                    <div className='tutorialContent'>
                        <h2 id='content'>Saturs</h2>
                        <div className='tutorialContentButtons'>
                            {createTutorialContentButtons()}
                        </div>
                    </div>
                ) : (
                    showTutorialSection(tutorialSection)
                )
            )}
        </main>
    )
}

export default Tutorial