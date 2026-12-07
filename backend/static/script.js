let term = "";

// Zeichen hinzufügen
function addCharacter(zeichen) {
    term = term + zeichen;
    document.getElementById("term").textContent = term;
}

// Gesamte Eingabe löschen
function clearDisplay() {
    term = "";
    document.getElementById("term").textContent = "0";
    document.getElementById("result").textContent = "";
}

// Letztes Zeichen löschen
function deleteCharacter() {
    term = term.slice(0, -1);

    if (term == "") {
        document.getElementById("term").textContent = "0";
    } else {
        document.getElementById("term").textContent = term;
    }
}

// Term an das Backend senden
async function calculate() {

    let response = await fetch("/calculate", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({term: term})
    });

    let data = await response.json();

    if (response.ok) {
        document.getElementById("result").textContent = data.result;
    } else {
        document.getElementById("result").textContent = data.error;
    }
}