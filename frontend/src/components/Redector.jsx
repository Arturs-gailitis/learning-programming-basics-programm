import { useRef } from 'react'
import '../style/Redector.css'

function Redector({ text, setText }) {
  const lineNumbersRef = useRef(null)

  const lineCount = text.split('\n').length

  // padara lai vienlaikus teksta laukums un līniju nummerācija ietu uz augšu vai arī uz leju  
  function handleScroll(event) {
    lineNumbersRef.current.scrollTop = event.currentTarget.scrollTop
  }
  
  // ieliek līniju rindā pareizu nummuru
  function addLineCount(index) {
    return index + 1
  }

  // funkcija ar kuru viedo indentāciju
  function createIndentation(event) {

    // ja nospieda Tab pogu
    if (event.key == "Tab") {
      
      // atceļ pogas orģinālo darbību, kas nepalīdzēja veidot indentāciju
      event.preventDefault()

      // iegūst redektora objektu
      const redector = event.currentTarget

      // iegūst kursora pozīciju skatoties indentāciju
      const cursorOriginalPosition = redector.selectionStart + 2

      // dabū tekstu pirms indentācijas un arī pēc tās
      const startText = text.slice(0, redector.selectionStart)
      const endText = text.slice(redector.selectionEnd)

      const newText = startText.concat("  ", endText)

      setText(newText)

      // saglabā kursora pozīciju pēc tab pogas nospiešanas
      requestAnimationFrame(() =>
        redector.setSelectionRange(cursorOriginalPosition, cursorOriginalPosition)
      )

    } 
  }

  return (
    <main className="redector">
      <div className="textRedector">
        <div className="lineNummeration" ref={lineNumbersRef} aria-hidden="true">
          {Array.from({ length: lineCount }, (_, index) => (
            <span className='lineNumber' key={index}>{addLineCount(index)}</span>
          ))}
        </div>
          <textarea className="redectorTextArea" value={text} onChange={(event) => setText(event.target.value)} onScroll={handleScroll} onKeyDown={createIndentation} wrap="off" spellCheck="false"
        />
      </div>
    </main>
  )
}

export default Redector