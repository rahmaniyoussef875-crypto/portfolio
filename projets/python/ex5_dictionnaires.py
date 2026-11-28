etudiants = {
    "E01": {"nom": "Ben Ali", "prenom": "Sami", "age": 20,
            "notes": {"maths": 14, "info": 16, "physique": 11}},
    "E02": {"nom": "Trabelsi", "prenom": "Leila", "age": 19,
            "notes": {"maths": 9, "info": 12, "physique": 8}},
    "E03": {"nom": "Gharbi", "prenom": "Karim", "age": 21,
            "notes": {"maths": 17, "info": 18, "physique": 15}},
    "E04": {"nom": "Jlassi", "prenom": "Nour", "age": 20,
            "notes": {"maths": 10, "info": 7, "physique": 13}},
}
e = etudiants["E03"]
print(e["prenom"], e["nom"], "- info :", e["notes"]["info"])
moyennes = {}
for id_, fiche in etudiants.items():
    notes = fiche["notes"].values()
    moyennes[id_] = round(sum(notes) / len(notes), 2)
print(moyennes)
for id_, m in moyennes.items():
    if m >= 10:
        print(etudiants[id_]["nom"])
meilleur = max(etudiants, key=lambda i: etudiants[i]["notes"]["maths"])
print(meilleur, etudiants[meilleur]["nom"], etudiants[meilleur]["notes"]["maths"])
etudiants["E05"] = {"nom": "Mejri", "prenom": "Ines", "age": 22,
                    "notes": {"maths": 13, "info": 15, "physique": 12}}
etudiants["E02"]["notes"]["physique"] = 10
print(etudiants["E02"])
matieres = etudiants["E01"]["notes"].keys()
moy_matieres = {}
for mat in matieres:
    notes = [f["notes"][mat] for f in etudiants.values()]
    moy_matieres[mat] = round(sum(notes) / len(notes), 2)
print(moy_matieres)
