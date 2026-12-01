import os
from flask import Flask, render_template, jsonify
app = Flask(__name__)

DATA = {
 "tronc": [
  {"nom":"Tronc Commun Scientifique","desc":"Sciences - Mathématiques, Physique, SVT","matieres":[
   {"nom":"التربية الإسلامية","cours":["La foi et la raison","Le Coran : source de guidances","Le Hadith : explication","Les valeurs de la solidarité","La famille en Islam","La protection de l'environnement en Islam","La justice et l'égalité","Le travail et l'effort"]},
   {"nom":"اللغة العربية","cours":["Al-Khabar et Al-Inchaa","Al-Mubtada et Al-Khabar","Al-Fi'l et Al-Fa'il","Al-Maf'oul Bih","An-Na't et Al-Man'out","Al-Hal","At-Tamyiz","Al-Istithnaa","La lecture : Le texte narratif","La lecture : Le texte descriptif","L'expression écrite : La production","La poésie arabe"]},
   {"nom":"Français","cours":["Le texte descriptif","Le texte narratif","Le portrait","La description d'un lieu","Le présent de l'indicatif","Le passé composé","L'imparfait","Le futur simple","Les adjectifs qualificatifs","Les pronoms personnels","La phrase simple et complexe","La production écrite"]},
   {"nom":"Mathématiques","cours":["Les ensembles et les nombres","Les opérations sur les nombres","Les puissances","Les racines carrées","Les identités remarquables","Les équations du 1er degré","Les inéquations","Les fonctions : généralités","Les fonctions affines","La géométrie : Thalès","La géométrie : Pythagore","Les vecteurs","La trigonométrie","Les statistiques"]},
   {"nom":"Physique-Chimie","cours":["La matière et ses états","Les mélanges","La masse volumique","L'électricité : Le circuit","La tension électrique","L'intensité du courant","La loi d'Ohm","La lumière","Les lentilles","La chimie : Les atomes","Les molécules","Les réactions chimiques","Le pH"]},
   {"nom":"Sciences de la Vie et de la Terre","cours":["La cellule : unité de vie","La division cellulaire","La digestion","La respiration","La circulation sanguine","La reproduction","La géologie : Les roches","Les séismes","Les volcans","L'écologie : Les écosystèmes","La biodiversité","La pollution"]},
   {"nom":"Histoire-Géographie","cours":["Le Maroc : Géographie physique","Le Maroc : La population","L'histoire du Maroc","La civilisation islamique","L'Europe au Moyen Âge","La géographie : Le climat","Les ressources naturelles","L'économie du Maroc"]},
   {"nom":"Anglais","cours":["Present Simple","Present Continuous","Past Simple","Past Continuous","Future Simple","Vocabulary : Family","Vocabulary : School","Vocabulary : Sports","Reading Comprehension","Writing : Paragraph","Listening"]},
   {"nom":"Informatique","cours":["Les composants de l'ordinateur","Le système d'exploitation","Microsoft Word","Microsoft Excel","Microsoft PowerPoint","Internet et la recherche","La sécurité informatique","L'algorithme"]},
   {"nom":"Philosophie","cours":["Introduction à la philosophie","La raison et la vérité","La conscience","La liberté"]},
   {"nom":"Éducation Physique","cours":["L'échauffement","Le football","Le basketball","L'athlétisme","La santé et le sport"]}
  ]},
  {"nom":"Tronc Commun Lettres et Sciences Humaines","desc":"Lettres - Arabe, Français, Histoire","matieres":[
   {"nom":"التربية الإسلامية","cours":["La foi","Les valeurs islamiques","Le Coran","Le Hadith","La famille","La solidarité"]},
   {"nom":"اللغة العربية","cours":["Al-Mubtada et Al-Khabar","Al-Fi'l et Al-Fa'il","Al-Maf'oul Bih","An-Na't","Al-Hal","La poésie","Le texte narratif","Le texte argumentatif","La production écrite","La rhétorique"]},
   {"nom":"Français","cours":["Le texte narratif","Le texte descriptif","Le texte argumentatif","Le théâtre","La poésie","Le présent","Le passé composé","L'imparfait","La production écrite"]},
   {"nom":"Histoire-Géographie","cours":["L'histoire du Maroc","La civilisation islamique","L'histoire de l'Europe","La géographie du Maroc","La population","Le climat","L'économie","Les ressources"]},
   {"nom":"Philosophie","cours":["Qu'est-ce que la philosophie ?","La raison","La vérité","La conscience","La liberté","Le bonheur"]},
   {"nom":"Anglais","cours":["Present Simple","Past Simple","Future","Vocabulary : Daily Life","Reading","Writing"]},
   {"nom":"Mathématiques","cours":["Les nombres","Les statistiques","Les fonctions","La géométrie","Les probabilités"]},
   {"nom":"Informatique","cours":["L'ordinateur","Word","Excel","Internet"]}
  ]},
  {"nom":"Tronc Commun Technologique","desc":"Technologie - Sciences et Techniques","matieres":[
   {"nom":"التربية الإسلامية","cours":["La foi","Les valeurs","La famille","Le travail"]},
   {"nom":"اللغة العربية","cours":["Al-Mubtada","Al-Fi'l","La lecture","La production écrite","La grammaire"]},
   {"nom":"Français","cours":["La communication","Le texte descriptif","Le texte narratif","La conjugaison","La production écrite"]},
   {"nom":"Mathématiques","cours":["Les ensembles","Les équations","Les fonctions affines","La géométrie","Thalès","Pythagore","Les statistiques","La trigonométrie"]},
   {"nom":"Physique-Chimie","cours":["La matière","L'électricité","La tension","La loi d'Ohm","La mécanique","La lumière","La chimie : Les atomes"]},
   {"nom":"Sciences de l'Ingénieur","cours":["Le dessin technique","La projection orthogonale","La mécanique : Les forces","Les matériaux","Les systèmes mécaniques","L'électricité de base"]},
   {"nom":"Informatique","cours":["L'ordinateur","Word","Excel","La programmation","L'algorithme"]},
   {"nom":"Anglais","cours":["Present Simple","Past Simple","Vocabulary : Technology","Reading"]}
  ]},
  {"nom":"Tronc Commun Professionnel Industriel","desc":"Professionnel - Industrie","matieres":[
   {"nom":"التربية الإسلامية","cours":["Les valeurs","La foi","Le travail"]},
   {"nom":"اللغة العربية","cours":["La communication","La grammaire","La lecture"]},
   {"nom":"Français","cours":["La communication professionnelle","Le CV","La lettre","La production écrite"]},
   {"nom":"Mathématiques","cours":["Le calcul professionnel","Les mesures","Les pourcentages","La géométrie pratique"]},
   {"nom":"Formation Professionnelle","cours":["La sécurité au travail","Les outils","La pratique en atelier","Le dessin technique","L'électricité de base","La maintenance"]}
  ]},
  {"nom":"Tronc Commun Professionnel Services","desc":"Professionnel - Services","matieres":[
   {"nom":"التربية الإسلامية","cours":["Les valeurs","La foi"]},
   {"nom":"اللغة العربية","cours":["La communication","La grammaire"]},
   {"nom":"Français","cours":["La communication","L'accueil client","La production écrite"]},
   {"nom":"Gestion","cours":["La comptabilité de base","Le commerce","La vente","Le marketing","L'entreprise"]},
   {"nom":"Informatique","cours":["Word","Excel","Internet","La bureautique"]}
  ]},
  {"nom":"Enseignement Originel - Option Chariaa","desc":"Originel - Chariaa","matieres":[
   {"nom":"التوثيق","cours":["Introduction au Tawthiq","Les contrats","Le mariage","L'héritage","Les actes notariés","La vente"]},
   {"nom":"الفقه","cours":["Les piliers de l'Islam","La prière","Le jeûne","La Zakat","Le Hajj","Les transactions"]},
   {"nom":"التفسير والحديث","cours":["Le Tafsir : Sourate Al-Fatiha","Le Tafsir : Sourate Al-Baqara","Le Hadith : Authentique","Les sciences du Hadith"]},
   {"nom":"اللغة العربية","cours":["La grammaire","La rhétorique","La littérature","La poésie","La production écrite"]},
   {"nom":"التربية الإسلامية","cours":["La foi","Les valeurs","La famille"]},
   {"nom":"Français","cours":["La communication","La grammaire","La production écrite"]},
   {"nom":"Histoire-Géographie","cours":["La civilisation islamique","L'histoire du Maroc"]}
  ]},
  {"nom":"Enseignement Originel - Option Langue Arabe","desc":"Originel - Langue Arabe","matieres":[
   {"nom":"اللغة العربية","cours":["La grammaire approfondie","La littérature arabe","La rhétorique","La poésie ancienne","La poésie moderne","La production écrite","Al-Balagha"]},
   {"nom":"التوثيق","cours":["Introduction au Tawthiq","Les contrats","Les actes"]},
   {"nom":"الفقه","cours":["Le Fiqh","La prière","Le jeûne","Les transactions"]},
   {"nom":"التفسير والحديث","cours":["Le Tafsir","Le Hadith","Les sciences du Coran"]},
   {"nom":"التربية الإسلامية","cours":["La foi","Les valeurs"]},
   {"nom":"Français","cours":["La communication","La grammaire"]},
   {"nom":"Philosophie","cours":["Introduction à la philosophie","La raison"]}
  ]}
 ],
 "1ere": [
  {"nom":"1ère Bac Sciences Expérimentales","desc":"Sciences Expérimentales","matieres":[]},
  {"nom":"1ère Bac Sciences Mathématiques","desc":"Sciences Mathématiques","matieres":[]},
  {"nom":"1ère Bac Lettres","desc":"Lettres","matieres":[]},
  {"nom":"1ère Bac Sciences Humaines","desc":"Sciences Humaines","matieres":[]},
  {"nom":"1ère Bac Sciences Économiques","desc":"Sciences Économiques","matieres":[]},
  {"nom":"1ère Bac Sciences de Gestion Comptable","desc":"Gestion Comptable","matieres":[]},
  {"nom":"1ère Bac Sciences et Technologies Électriques","desc":"Technologies Électriques","matieres":[]},
  {"nom":"1ère Bac Sciences et Technologies Mécaniques","desc":"Technologies Mécaniques","matieres":[]},
  {"nom":"1ère Bac Arts Appliqués","desc":"Arts Appliqués","matieres":[]},
  {"nom":"1ère Bac Professionnel - 20 Filières","desc":"20 Filières Professionnelles - Titres seulement","matieres":[]}
 ],
 "2eme": [
  {"nom":"2ème Bac Sciences Physiques","desc":"Sciences Physiques","matieres":[]},
  {"nom":"2ème Bac Sciences de la Vie et de la Terre","desc":"SVT","matieres":[]},
  {"nom":"2ème Bac Sciences Mathématiques A","desc":"Sciences Math A","matieres":[]},
  {"nom":"2ème Bac Sciences Mathématiques B","desc":"Sciences Math B","matieres":[]},
  {"nom":"2ème Bac Sciences Agronomiques","desc":"Agronomiques","matieres":[]},
  {"nom":"2ème Bac Lettres","desc":"Lettres","matieres":[]},
  {"nom":"2ème Bac Sciences Humaines","desc":"Sciences Humaines","matieres":[]},
  {"nom":"2ème Bac Sciences Économiques","desc":"Sciences Économiques","matieres":[]},
  {"nom":"2ème Bac Sciences de Gestion Comptable","desc":"Gestion Comptable","matieres":[]},
  {"nom":"2ème Bac Sciences et Technologies Électriques","desc":"Technologies Électriques","matieres":[]},
  {"nom":"2ème Bac Sciences et Technologies Mécaniques","desc":"Technologies Mécaniques","matieres":[]},
  {"nom":"2ème Bac Arts Appliqués","desc":"Arts Appliqués","matieres":[]},
  {"nom":"2ème Bac Sciences et Technologies du Bâtiment","desc":"Bâtiment","matieres":[]},
  {"nom":"2ème Bac Sciences et Technologies de l'Environnement","desc":"Environnement","matieres":[]},
  {"nom":"2ème Bac Chariaa - Enseignement Originel","desc":"Chariaa","matieres":[]},
  {"nom":"2ème Bac Langue Arabe - Enseignement Originel","desc":"Langue Arabe","matieres":[]},
  {"nom":"2ème Bac Professionnel - 20 Filières","desc":"20 Filières Professionnelles - Titres seulement","matieres":[]}
 ]
}

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/api/<level>")
def get_level(level):
    return jsonify(DATA.get(level, []))

@app.route("/api/search/<level>/<q>")
def search(level, q):
    q = q.lower()
    out = []
    for f in DATA.get(level, []):
        text = (f["nom"]+" "+f["desc"]+" "+" ".join([m["nom"] for m in f["matieres"]])).lower()
        if q in text:
            out.append(f)
    return jsonify(out)

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)