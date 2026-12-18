const ApiAdress = 'http://127.0.0.1:8000'

// aizsūta parasto kodu uz backend un pēc tam dabū tā koda rezultātu
export function postCode(text){

    let result = fetch(ApiAdress + '/code', {
        method: 'POST',
        headers: {
            'Content-type': 'application/json'
        },
        body: JSON.stringify({text})
    }).then(response => response.json())

    return result
}

// aizsūta signālu, ka vajag apturēt kodas darbību
export async function stopCode() {
    return fetch(ApiAdress + '/endRun', {
        method: 'POST'
    })
}

// aizsūta pieprasījumu lai pārbaudītu lietotāju
export async function verifyUser(usernameOrEmail, password) {
    
    const result = fetch(ApiAdress + '/verifyUser', {
        method: 'POST',
        headers: {
            'Content-type': 'application/json'
        },
        body: JSON.stringify({usernameOrEmail, password})
    }).then(response => response.json())

    return result
}

// aizsūta pieprasījumu, ka vajag veidot jaunu lietotāja kontu
export async function createNewUser(username, email, password) {
    
    const result = fetch(ApiAdress + '/createUser', {
        method: 'POST',
        headers: {
            'Content-type': 'application/json'
        },
        body: JSON.stringify({username, email, password})
    }).then(response => response.json())

    return result
}

// aizsūta pieprasījuu, ka vajag lai serveris atsūta eksperimentālās daļas informāciju pa konkrēto pamācības sekciju
export async function getExperimentalInfo(sectionTitle) {
    
    const result = fetch(ApiAdress + '/experimental?sectionTitle=' + encodeURIComponent(sectionTitle), {
        method: 'GET',
    }).then(response => response.json())

    return result
}

// aizsūta pieprasījumu, ka vajag iegūt vērtības, kuras varēs nomainīt eksperimentālajā daļā
export async function getExperimentalCodeValues(file, valueCount) {
    
    const result = fetch(ApiAdress + '/experimentalValues?fileName=' + file + "&valueCount=" + valueCount, {
        method: 'GET',
    }).then(response => response.json())

    return result
}

// aizsūta pieprasījumu, ka vajag nomainīt konkrētu eksperimentālās daļas kodu un arī iegūt rezultātu
export async function runExperimentalCode(newValues, code) {
    
    const result = fetch(ApiAdress + '/experimental', {
        method: 'POST',
        headers: {
            'Content-type': 'application/json'
        },
        body: JSON.stringify({newValues, code})
    }).then(response => response.json())

    return result
}