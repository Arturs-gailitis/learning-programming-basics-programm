import { useState } from 'react'

import { verifyUser } from '../API/apiConnection'

import "../style/Form.css"

function Login({setUserValid}) {

    const [usernameOrEmail, setUserNameOrEmail] = useState('')
    const [password, setPassword] = useState('')

    const [errorMessage, setErrorMessage] = useState('') 

    async function validateUser(event) {

        event.preventDefault()

        const response = await verifyUser(usernameOrEmail, password)

        if (response.result == true) {

            setUserValid(true)

        } else {
            
            const errorMessages = response.errorMessage
            const message = errorMessages[0] + '\n' + errorMessages[1]
            setErrorMessage(message)
        }

    }

    return (
        <main className='Form'>

            <div className="FormArea">

                <h1 className="formTitle" >Pieslēgšanās</h1>
                <form onSubmit={validateUser}>
                    {errorMessage.trim() != '' && (
                        <p className="formErrorText">{errorMessage}</p>
                    )}
                    <label className="formLabel">Lietotājvārds vai Epasts: </label>
                    <input className="formInput" type="text" required onChange={(event) => setUserNameOrEmail(event.target.value)}></input>

                    <label className="formLabel">Parole: </label>
                    <input className="formInput" type="password" required onChange={(event) => setPassword(event.target.value)}></input>

                    <button className="formButton" type='submit'>Pieslēgties</button>
                </form>

            </div>

        </main>
    )
}

export default Login