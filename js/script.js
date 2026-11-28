var boutons = document.querySelectorAll(".acc-btn");

for (var i = 0; i < boutons.length; i++) {
    boutons[i].addEventListener("click", ouvrir);
}

function ouvrir() {
    var panneau = this.nextElementSibling;
    var dejaOuvert = panneau.classList.contains("ouvert");
    var panneaux = document.querySelectorAll(".acc-panel");

    for (var i = 0; i < panneaux.length; i++) {
        panneaux[i].classList.remove("ouvert");
    }

    if (dejaOuvert == false) {
        panneau.classList.add("ouvert");
    }
}

var form = document.getElementById("form-contact");

if (form != null) {
    form.addEventListener("submit", verifier);
}

function erreur(id) {
    var valeur = document.getElementById(id).value.trim();

    if (valeur == "") {
        return "Ce champ est obligatoire.";
    }
    if (id == "email" && (valeur.indexOf("@") == -1 || valeur.indexOf(".") == -1)) {
        return "Entrez un email valide, par exemple nom@domaine.tn.";
    }
    if (id == "message" && valeur.length < 20) {
        return "Le message doit contenir au moins 20 caractères.";
    }
    return "";
}

function verifier(e) {
    e.preventDefault();
    var champs = ["nom", "prenom", "email", "objet", "message"];
    var valide = true;
    document.getElementById("confirmation").textContent = "";

    for (var i = 0; i < champs.length; i++) {
        var msg = erreur(champs[i]);
        document.getElementById("err-" + champs[i]).textContent = msg;
        if (msg != "") {
            valide = false;
        }
    }

    if (valide) {
        document.getElementById("confirmation").textContent = "Message envoyé. Merci, je vous réponds bientôt.";
        form.reset();
    }
}
