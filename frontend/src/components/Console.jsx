import '../style/Console.css'

function Console({codeResult, errorText}) {

    const resultLenght = codeResult.length

    // pārtaisa rezultātu no masīva uz string
    function fixResultFormat(result) {

        if (resultLenght == 0) {
            return ""
        }

        let resultText = result[0];

        for (let i = 1; i < resultLenght; i++) {
            resultText = resultText + '\n' + result[i];
        }

        return resultText
    }

    return (
        <main className='Console'>
            <div id='Header'>Konsole</div>
            {errorText.trim() == '' ? (
                <textarea value={fixResultFormat(codeResult)} className='TextArea' readOnly wrap='off'></textarea>
            ) : (
                <textarea value={errorText} className='TextArea Error' readOnly wrap='off'></textarea>
            )}
        </main>
    )
}

export default Console