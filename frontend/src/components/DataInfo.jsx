import '../style/DataInfo.css'

function DataInfo({ data }) {
    
    let tableRows = []

    // pārtiasa priekš datu informācijas tabulas pareizā bool pseidokoda sintaksē
    function formatingBool(value, type) {

        if (type == "loģiskais") {
            
            const result = value ? "patiess" : "nepatiess"

            return String(result)

        } else if (type == "saraksts") {

            let changedArray = []
            let result = ""

            for (let i = 0; i < value.length; i++) {

                const valueType = typeof value[i]

                if (valueType == "boolean") {
                    changedArray.push(value[i] ? "patiess" : "nepatiess")
                } else {
                    changedArray.push(value[i])
                }
            }

            if (changedArray.length == 0) {
                return "[" + "]"
            }

            for (let i = 0; i < changedArray.length; i++) {

                if (i == 0) {
                    result = "[" + String(changedArray[i])
                } else {
                    result = result + ", " + String(changedArray[i]) 
                }
            }

            result = result + "]"

            return result
        
        // skatās vai vērtība ir pārvērsta par veselu skaitli pat ja vajag tas būt kā daļskaitlis
        } else if (type == "daļskaitlis" && Number.isInteger(value)) {

            return value + ".0"
        }

        return String(value)
    }

    for (const name in data) {

        let value = data[name][0]
        const dataType = data[name][1]

        const changedValue = formatingBool(value, dataType)

        tableRows.push(
            <tr key={name}>
                <td>{name}</td>
                <td>{changedValue}</td>
                <td>{dataType}</td>
            </tr>
        )
    }

    return (
        <main className='DataInfo'>
            <table>
                <thead>
                    <tr>
                        <th>Nosaukums</th>
                        <th>Vērtība</th>
                        <th>Datu tips</th>
                    </tr>
                </thead>
                <tbody>
                    {tableRows}
                </tbody>
            </table>
        </main>
    )
}

export default DataInfo