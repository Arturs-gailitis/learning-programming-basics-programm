import { useEffect, useState } from 'react'

import { getExperimentalCodeValues, runExperimentalCode } from '../API/apiConnection'

import "../style/Experimental.css"

function Experimental({sectionTitle, code, valueCount, file}) {

    const [codeText, setCodeText] = useState("")
    const [inputCount, setInputCount] = useState(0)
    const [fileName, setFileName] = useState("")
    const [values, setValues] = useState([])

    useEffect(() => {
        setStartInfo(file, valueCount)
    }, [sectionTitle])

    // nomaina koda daļai atiecīgās mainīgo vērtības
    async function runExperimental(newValues) {

        const codeLines = code.split('\n')

        const request = await runExperimentalCode(newValues, codeLines)

        setCodeText(request.code)
    }

    // saglabāti visi esperimentālās dalas vajadzīgie mainīgie
    async function setStartInfo(file, valueCount) {

        const result = await getExperimentalCodeValues(file, valueCount)

        setCodeText(code)
        setInputCount(valueCount)
        setFileName(file)
        setValues(result.values)
    }
    
    // nomainās tiek saglabātas lietotāju nomainītās mainīgo vērtības
    async function changeValue(event, index) {

        // izveido jaunu kopiju ar mainīgo vērtībām
        let valuesCopy = [...values]

        valuesCopy[index] = event.target.value

        runExperimental(valuesCopy)

        setValues(valuesCopy)
    }

    // izveido atbilstošā daudzumā ievades laukumus
    function createInputLine() {

        if (inputCount == 1) {

            return (
                <div className='experimentalInputLine'>
                    <label className='experimentalLabel'>Mainīgais x: </label>
                    <input className='experimentalInput' defaultValue={values[0]} onBlur={(event) => changeValue(event, 0)}></input>
                </div>
            )
        
        } else if (inputCount == 2) {

            return (
                <>
                    <div className='experimentalInputLine'>
                        <label className='experimentalLabel'>Mainīgais x: </label>
                        <input className='experimentalInput' defaultValue={values[0]} onBlur={(event) => changeValue(event, 0)}></input>
                    </div>
                    <div className='experimentalInputLine'>
                        <label className='experimentalLabel'>Mainīgais y: </label>
                        <input className='experimentalInput' defaultValue={values[1]} onBlur={(event) => changeValue(event, 1)}></input>
                    </div>
                </>
            )
        
        } else {

            return (
                <>
                    <div className='experimentalInputLine'>
                        <label className='experimentalLabel'>Mainīgais x: </label>
                        <input className='experimentalInput' defaultValue={values[0]} onBlur={(event) => changeValue(event, 0)}></input>
                    </div>
                    <div className='experimentalInputLine'>
                        <label className='experimentalLabel'>Mainīgais y: </label>
                        <input className='experimentalInput' defaultValue={values[1]} onBlur={(event) => changeValue(event, 1)}></input>
                    </div>
                    <div className='experimentalInputLine'>
                        <label className='experimentalLabel'>Mainīgais z: </label>
                        <select className='experimentalSelect' defaultValue={values[3]} onChange={(event) => changeValue(event, 2)}>
                            {createSelectList(fileName)}
                        </select>
                    </div>
                </>
            )
        }
    }

    // izveido atbilstošā daudzumā nolaižamā saraksta elementus
    function createSelectList(filename) {

        if (filename == 'comparison.txt') {
            
            return (
                <>
                    <option value={'vienads'}>vienads</option>
                    <option value={'nevienads'}>nevienads</option>
                    <option value={'lielaks'}>lielaks</option>
                    <option value={'vismaz'}>vismaz</option>
                    <option value={'mazaks'}>mazaks</option>
                    <option value={'neparsniedz'}>neparsniedz</option>
                </>
            )
        
        } else if (filename == 'logical.txt') {

            return (
                <>
                   <option value={'un'}>un</option>
                   <option value={'vai'}>vai</option> 
                </>
            )

        } else {

            return (
                <>
                    <option value={'+'}>+</option>
                    <option value={'-'}>-</option>
                    <option value={'*'}>*</option>
                    <option value={'/'}>/</option>
                </>
            )
        }
    }

    return (
        <div className='experimentalSection'>
            <div className='codeTextArea experimental'>
                {codeText}
            </div>

            <div className='experimentalInputZone'>
                {createInputLine()}
            </div>
        </div>
    )
}

export default Experimental