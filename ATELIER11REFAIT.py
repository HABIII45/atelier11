#Dans la vie quotidienne comme en entreprise, il est essentiel de suivre ses
# dépenses afin de mieux gérer son budget.
#Dans cet atelier, vous êtes chargé.e de développer un mini-projet en 
# Python permettant d’enregistrer et de consulter des dépenses à partir du terminal.
#Ce projet se réalise uniquement en Python, sans interface graphique, 
# en utilisant les bases du langage déjà vues.
#Fonctionnalités attendues
#Ajouter une dépense :
#montant
#catégorie
#description
#Afficher la liste de toutes les dépenses
#Calculer et afficher le total des dépenses
#Afficher les dépenses par catégorie


liste_depense=[]

nbre_depense=input("quel est le nombre de depense que vous souhaitez enregistrer? : ")
if nbre_depense.isnumeric():
    nbre_depense=int(nbre_depense)
else:
    print("veuillez saisir que des nombres positifs")
for i in range(nbre_depense):
    
    print((f"ajouter votre {i+1} dépense"))
    categorie=input("choisir une categorie")
    nbre_souscat=int(input("cOMBIEN DE SOUS CATEGORIES SOUHAITEZ VOUS ENREGISTRER? : "))
    for i in range(nbre_souscat):
     print("pour cette categorie remplir les depenses effelctuer :")
     cat=input(f"saisir la {i+1}categorie")
     montant=int(input(f"saisir le montant"))
     montant_total=0
     montant_total+=montant
     description=input("faire une petite description ")
    maliste_depense={"montants":montant_total,"categorie":categorie,"description":description
                    }
  

    
    liste_depense.append(maliste_depense)
   
print(liste_depense)

somme_depense=sum(dep['montants']for dep in liste_depense)
print("voici la somme totale des depenses:",somme_depense)
    
