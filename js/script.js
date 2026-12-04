var form = document.getElementById("form-contact");

if (form) {
    form.onsubmit = verifier;
}

function verifier() {
    var nom = document.getElementById("nom").value.trim();
    var prenom = document.getElementById("prenom").value.trim();
    var email = document.getElementById("email").value.trim();
    var objet = document.getElementById("objet").value;
    var message = document.getElementById("message").value.trim();

    if (nom == "") {
        alert("Veuillez saisir votre nom.");
        return false;
    }
    if (prenom == "") {
        alert("Veuillez saisir votre prénom.");
        return false;
    }
    if (email == "") {
        alert("Veuillez saisir votre adresse e-mail.");
        return false;
    }
    if (email.indexOf("@") == -1) {
        alert("L'adresse e-mail n'est pas valide (il manque @).");
        return false;
    }
    if (objet == "") {
        alert("Veuillez choisir un objet.");
        return false;
    }
    if (message == "") {
        alert("Veuillez saisir votre message.");
        return false;
    }
    if (message.length < 20) {
        alert("Le message doit contenir au moins 20 caractères.");
        return false;
    }

    document.getElementById("confirmation").textContent = "Merci " + nom + " ! Votre message a bien été envoyé.";
    return false;
}

