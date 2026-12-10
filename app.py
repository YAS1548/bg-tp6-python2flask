import json  #(modules : slides 46-50, JSON : slide 33)
from flask import Flask, render_template, request  # On importe Flask (slide 98), render_template (slide 113) et request pour lire un formulaire (slide 132)

app = Flask(__name__)  # (slide 99)

# Liste de dictionnaires "persons" : chaque dictionnaire a les clés nom, prenom, points (listes : slides 26-27, dictionnaires : slide 31, liste de dictionnaires : slide 32)
persons = [  # On ouvre la liste (les éléments sont séparés par des virgules)
    {"nom": "nom1", "prenom": "prenom1", "points": 5},  # Première personne : un dictionnaire clé:valeur (slide 31)
    {"nom": "nom2", "prenom": "prenom2", "points": 10},  # Deuxième personne
    {"nom": "nom3", "prenom": "prenom3", "points": 15}  # Troisième personne (pas de virgule après le dernier élément)
]  # On ferme la liste


def calculer_totaux():  # On définit une fonction (slide 41) qui calcule le nombre de lignes et le total des points
    lignes = len(persons)  # len() donne le nombre d'éléments de la liste : c'est le nombre de lignes du tableau (liste : slide 26)
    points = 0  # On initialise le total de points à 0 (variable créée à l'affectation : slide 24)
    for person in persons:  # Boucle for qui parcourt chaque personne de la liste (boucles : slide 38)
        points = points + person["points"]  # On ajoute les points de cette personne au total (opérateur + : slide 34, accès à une clé du dictionnaire : slide 31)
    return lignes, points  # La fonction renvoie les deux résultats (fonctions : slide 41)


def afficher_index():  # Fonction qui construit la page d'accueil (on l'utilise dans plusieurs routes, pour ne pas répéter le code : slide 41)
    lignes, points = calculer_totaux()  # On appelle notre fonction et on récupère les deux valeurs dans lignes et points (slide 41)
    return render_template("index.html", persons=persons, lignes=lignes, points=points)  # On renvoie index.html en lui passant les variables, qu'on affichera avec Jinja (slides 113, 126, 139)


@app.route("/")  # Décorateur : on associe la route "/" à la fonction juste en dessous (slides 105-108)
def index():  # Fonction appelée quand le navigateur demande localhost:5000 sans rien après le port (slide 102)
    return afficher_index()  # On renvoie la page d'accueil avec le tableau (slides 109-113)


@app.route("/formAdd")  # Route qui affiche le formulaire d'ajout (slides 105-108, scénario d'insertion du TP slide 7)
def formAdd():  # Fonction associée à la route /formAdd
    return render_template("formAdd.html")  # On renvoie le document formAdd.html qui est dans le dossier templates (slides 113 et 115)


@app.route("/addPerson", methods=["GET", "POST"])  # Route qui reçoit le formulaire d'ajout ; on précise les méthodes HTTP acceptées (slide 132)
def addPerson():  # Fonction associée à la route /addPerson
    if request.method == "POST":  # Condition if : on traite les données seulement si le formulaire a été envoyé en POST (conditions : slides 35-36)
        nom = request.form["nom"].strip()  # On lit le champ name="nom" du formulaire (request.form : slide 132) ; strip() enlève les espaces autour
        prenom = request.form["prenom"].strip()  # On lit le champ name="prenom" du formulaire (slide 132)
        points_saisis = request.form["points"].strip()  # On lit le champ name="points" ; il arrive sous forme de texte (slide 132)
        if nom != "" and prenom != "" and points_saisis.isdigit():  # On vérifie que les champs ne sont pas vides et que les points sont un nombre entier (conditions et opérateurs logiques : slides 34-36)
            nouvelle_personne = {"nom": nom, "prenom": prenom, "points": int(points_saisis)}  # On crée un nouveau dictionnaire ; int() convertit le texte en nombre (slides 31 et 132)
            persons.append(nouvelle_personne)  # On ajoute la personne à la fin de la liste : une liste est modifiable (slides 26-27)
        return afficher_index()  # On renvoie la page d'accueil avec le tableau mis à jour (slide 113)
    return render_template("formAdd.html")  # Si on arrive ici en GET (sans formulaire envoyé), on affiche simplement le formulaire (slide 113)


@app.route("/formDelete")  # Route qui affiche le formulaire de suppression (slides 105-108, scénario de suppression du TP slide 8)
def formDelete():  # Fonction associée à la route /formDelete
    return render_template("formDelete.html")  # On renvoie formDelete.html (slides 113 et 115)


@app.route("/deletePerson", methods=["GET", "POST"])  # Route qui reçoit le formulaire de suppression, en POST (slide 132)
def deletePerson():  # Fonction associée à la route /deletePerson
    if request.method == "POST":  # On traite les données seulement si le formulaire a été envoyé en POST (slides 35-36)
        id_saisi = request.form["id"].strip()  # On lit le champ name="id" du formulaire (request.form : slide 132)
        if id_saisi.isdigit():  # On vérifie que ce qu'on a reçu est bien un nombre entier (slide 35)
            numero = int(id_saisi)  # On convertit le texte en entier (slide 132)
            if 1 <= numero <= len(persons):  # On vérifie que le numéro correspond à une ligne existante (opérateurs de comparaison : slide 34)
                persons.pop(numero - 1)  # On retire l'élément de la liste ; l'index d'une liste commence à 0, donc on fait numero - 1 (listes : slides 26-27)
        return afficher_index()  # On renvoie la page d'accueil avec le tableau mis à jour (slide 113)
    return render_template("formDelete.html")  # Si on arrive ici en GET, on affiche le formulaire (slide 113)


@app.route("/dataJson")  # Route qui affiche le contenu du tableau en JSON (bouton "Console Tableau")
def dataJson():  # Fonction associée à la route /dataJson
    lignes, points = calculer_totaux()  # On récupère le nombre de lignes et le total des points (fonctions : slide 41)
    donnees = {"data": persons, "lignes": lignes, "points": points}  # Dictionnaire qui regroupe les 3 variables persons, lignes et points (slides 31-32)
    data_json = json.dumps(donnees)  # json.dumps() transforme le dictionnaire en texte JSON (slide 33)
    return render_template("dataJson.html", data_json=data_json)  # On envoie le texte JSON au template pour l'afficher avec {{ }} (slides 126 et 128)


if __name__ == "__main__":  # Ce bloc s'exécute seulement quand on lance directement "py app.py" (structure d'un programme Python : slide 56)
    app.run(debug=True)  # On démarre le serveur Flask : il écoute sur le port 5000 (slides 89-92) ; debug=True recharge le serveur à chaque modification