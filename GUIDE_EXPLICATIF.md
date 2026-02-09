# GUIDE COMPLET - PROJET PROPAGATION DU VIRUS
## Pour débutants en IA

---

## 🎯 OBJECTIF DU PROJET

Créer un système intelligent qui détermine comment un virus se propage dans différentes tranches d'âge et propose des actions adaptées.

---

## 📚 PARTIE 1 : LES TROIS SCÉNARIOS (Algorithme de recherche)

  ### Scénario 1 : Faible Risque (5-10 ans)
  - **Taux d'infection** : 3%
  - **Population cible** : Enfants
  - **Niveau de risque** : FAIBLE
  - **Actions** :
    - Surveillance légère
    - Prévention basique à l'école
    - Information aux parents

### Scénario 2 : Risque Modéré (12-20 ans)
- **Taux d'infection** : 5%
- **Population cible** : Adolescents et jeunes adultes
- **Niveau de risque** : MODÉRÉ
- **Actions** :
  - Surveillance accrue
  - Campagnes de sensibilisation
  - Vaccination ciblée
  - Dépistage dans les établissements

### Scénario 3 : Risque Élevé (25-50 ans)
- **Taux d'infection** : 15%
- **Population cible** : Adultes
- **Niveau de risque** : ÉLEVÉ
- **Actions** :
  - Mesures sanitaires renforcées
  - Dépistage systématique
  - Isolement des cas positifs
  - Traitement prioritaire
  - Télétravail recommandé

---

## 🌳 PARTIE 2 : ARBRE DE DÉCISION

### Qu'est-ce qu'un arbre de décision ?

C'est un diagramme qui aide à prendre des décisions en fonction de critères. Ici, le critère principal est **l'âge**.

### Structure de notre arbre :

```
                    RACINE: POPULATION TOTALE
                              |
        ┌─────────────────────┼─────────────────────┐
        |                     |                     |
   BRANCHE 1            BRANCHE 2              BRANCHE 3
   5-10 ans             12-20 ans              25-50 ans
   Risque: 3%           Risque: 5%             Risque: 15%
        |                     |                     |
   ┌────┴────┐          ┌────┴────┐           ┌────┴────┐
FEUILLE 1  FEUILLE 2  FEUILLE 3  FEUILLE 4  FEUILLE 5  FEUILLE 6
Exposé     Sain       Exposé     Sain       Exposé     Sain
```

### Comment ça fonctionne ?

1. **ENTRÉE** : On donne l'âge d'une personne
2. **DÉCISION** : L'arbre détermine dans quelle tranche elle se trouve
3. **RÉSULTAT** : On obtient le risque et les actions recommandées

### Exemple concret :

**Question** : Une personne a 15 ans, quel est son risque ?

**Parcours dans l'arbre** :
- Racine → Population
- Branche → 12-20 ans (car 15 est entre 12 et 20)
- Risque → 5%
- Actions → Surveillance accrue, sensibilisation, vaccination ciblée

---

## 💻 PARTIE 3 : LE PROGRAMME PYTHON

### Les composants du programme :

#### 1. **Dictionnaires de données**
```python
TAUX_CONTAMINATION = {
    "5-10 ans": 0.03,    # 3% = 0.03
    "12-20 ans": 0.05,   # 5% = 0.05
    "25-50 ans": 0.15    # 15% = 0.15
}
```
→ Stocke les taux d'infection par tranche d'âge

#### 2. **Classe SimulateurVirus**
C'est le cœur du programme. Elle contient :

- `__init__()` : Initialise le simulateur avec les données de population
- `calculer_exposition()` : Calcule combien de personnes sont exposées
- `afficher_resultats()` : Montre les résultats à l'écran
- `generer_graphique()` : Crée des graphiques visuels
- `exporter_csv()` : Sauvegarde les données dans un fichier Excel

#### 3. **Classe ArbreDecision**
Implémente la logique de l'arbre :

- `evaluer_risque(age)` : Détermine le risque selon l'âge
- `afficher_arbre()` : Affiche la structure de l'arbre

#### 4. **Fonction main()**
Orchestre tout le programme :
1. Affiche l'arbre de décision
2. Demande les données de population
3. Lance la simulation
4. Affiche et sauvegarde les résultats

---

## 🚀 COMMENT UTILISER LE PROGRAMME

### Étape 1 : Installation des bibliothèques

Ouvrez votre terminal et tapez :
```bash
pip install pandas matplotlib
```

### Étape 2 : Exécuter le programme

```bash
python propagation_virus.py
```

### Étape 3 : Entrer les données

Le programme vous demandera :
```
Population 5-10 ans: 1000
Population 12-20 ans: 1500
Population 25-50 ans: 2000
```

### Étape 4 : Consulter les résultats

Le programme va :
- ✅ Afficher les résultats dans le terminal
- 📊 Créer un graphique (resultats_propagation.png)
- 💾 Créer un fichier CSV (resultats_virus.csv)

---

## 📊 EXEMPLE DE RÉSULTATS

### Pour une population de :
- 5-10 ans : 1000 personnes
- 12-20 ans : 1500 personnes
- 25-50 ans : 2000 personnes

### Résultats attendus :
- **5-10 ans** : 30 exposés (3% de 1000)
- **12-20 ans** : 75 exposés (5% de 1500)
- **25-50 ans** : 300 exposés (15% de 2000)
- **TOTAL** : 405 exposés sur 4500 personnes = 9% global

---

## 🧠 CONCEPTS IA UTILISÉS

### 1. **Algorithme de recherche**
L'arbre de décision EST un algorithme de recherche. Il "cherche" la bonne catégorie en parcourant les branches.

### 2. **Classification**
Le programme classe les personnes en catégories (tranches d'âge) puis en sous-catégories (exposé/sain).

### 3. **Système expert**
Le programme contient des "règles expertes" (les actions recommandées) qui imitent le raisonnement d'un épidémiologiste.

### 4. **Modélisation prédictive**
On prédit le nombre d'exposés à partir des taux de contamination.

---

## 🔧 PERSONNALISATION

### Modifier les taux de contamination :

Dans le code, changez :
```python
TAUX_CONTAMINATION = {
    "5-10 ans": 0.03,   # Changez 0.03 par le nouveau taux
    "12-20 ans": 0.05,  # Exemple: 0.07 pour 7%
    "25-50 ans": 0.15
}
```

### Ajouter des tranches d'âge :

```python
TAUX_CONTAMINATION = {
    "5-10 ans": 0.03,
    "12-20 ans": 0.05,
    "25-50 ans": 0.15,
    "50-65 ans": 0.10,  # NOUVELLE TRANCHE
}
```

---

## 📝 QUESTIONS FRÉQUENTES

**Q: Pourquoi utiliser des classes ?**
R: Les classes organisent le code et permettent de réutiliser facilement les fonctionnalités.

**Q: C'est quoi pandas et matplotlib ?**
R: 
- pandas : bibliothèque pour manipuler les données (tableaux)
- matplotlib : bibliothèque pour créer des graphiques

**Q: Comment lire le fichier CSV ?**
R: Ouvrez-le avec Excel, LibreOffice ou Google Sheets.

**Q: Le programme utilise vraiment l'IA ?**
R: Oui ! L'arbre de décision est une technique d'IA classique pour la classification.

---

## 🎓 POUR ALLER PLUS LOIN

### Améliorations possibles :

1. **Machine Learning** : Entraîner un modèle pour prédire les taux automatiquement
2. **Simulation Monte Carlo** : Ajouter de l'aléatoire pour simuler différents scénarios
3. **Interface graphique** : Créer une application avec Tkinter
4. **Base de données** : Stocker les résultats dans une base de données
5. **Analyse temporelle** : Suivre l'évolution dans le temps

---

## ✅ CHECKLIST DU TRAVAIL

- ✅ Partie 1 : Algorithme de recherche → Trois scénarios définis
- ✅ Partie 2 : Arbre de décision → Structure et actions définies
- ✅ Partie 3 : Programme Python → Code complet avec bibliothèques

---

## 📞 AIDE SUPPLÉMENTAIRE

Si vous avez des questions :
1. Relisez ce guide
2. Testez le programme étape par étape
3. Modifiez petit à petit pour comprendre
4. N'hésitez pas à expérimenter !

**Bonne chance avec votre projet ! 🚀**
