commandes = [
    {"id": 1, "client": "Amel",
     "articles": [("clavier", 2, 45.0), ("souris", 1, 20.0)],
     "tags": {"urgent", "cadeau"}},
    {"id": 2, "client": "Bilel",
     "articles": [("écran", 1, 300.0)],
     "tags": {"urgent"}},
    {"id": 3, "client": "Amel",
     "articles": [("câble", 5, 5.0), ("clavier", 1, 45.0)],
     "tags": set()},
    {"id": 4, "client": "Chiraz",
     "articles": [("souris", 3, 20.0), ("écran", 2, 300.0)],
     "tags": {"cadeau", "fragile"}},
]
totaux = {}
for c in commandes:
    totaux[c["id"]] = sum(q * p for _, q, p in c["articles"])
print(totaux)
depenses = {}
for c in commandes:
    depenses[c["client"]] = depenses.get(c["client"], 0) + totaux[c["id"]]
print(depenses)
articles = {nom for c in commandes for nom, _, _ in c["articles"]}
print(articles)
quantites = {}
for c in commandes:
    for nom, q, _ in c["articles"]:
        quantites[nom] = quantites.get(nom, 0) + q
print(quantites)
tags = set()
for c in commandes:
    tags |= c["tags"]  
print(tags)
urgentes = [c["id"] for c in commandes if "urgent" in c["tags"]]
print(urgentes)
top = max(depenses, key=depenses.get)
print(top, depenses[top])
