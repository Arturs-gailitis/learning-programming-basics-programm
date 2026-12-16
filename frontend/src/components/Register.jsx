import { useState } from 'react'

import { createNewUser } from '../API/apiConnection'

import "../style/Form.css"

function Register({setUserValid, setRegisterState}) {

    const [username, setUsername] = useState('')
    const [email, setEmail] = useState('')
    const [password, setPassword] = useState('')

    const [errorMessage, setErrorMessage] = useState('') 

    // funkcija, ar kuru veido jaunu lietotāju
    async function createUser(event) {

        event.preventDefault()

        const response = await createNewUser(username, email, password)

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

                <h1 className="formTitle" >Reģistrācija</h1>
                <form onSubmit={createUser}>
                    {errorMessage.trim() != '' && (
                        <p className="formErrorText">{errorMessage}</p>
                    )}
                    <label className="formLabel">Lietotājvārds: </label>
                    <input className="formInput" type="text" required onChange={(event) => setUsername(event.target.value)}></input>

                    <label className="formLabel">Epasts: </label>
                    <input className="formInput" type="email" required onChange={(event) => setEmail(event.target.value)}></input>

                    <label className="formLabel">Parole: </label>
                    <input className="formInput" type="password" required onChange={(event) => setPassword(event.target.value)}></input>

                    <button className="formButton" type='submit'>Reģistrēties</button>

                    <button className='formButton' onClick={() => setRegisterState(false)}>Iet atpakaļ uz pieslēgšanos</button>
                </form>

            </div>

        </main>
    )
}

export default Register