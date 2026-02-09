# RAPPORT DE PROJET
## Propagation d'un Virus - Analyse par Tranches d'Âge

**Auteur:** Étudiant(e) en IA  
**Date:** Février 2026  
**Contexte:** Détermination de la propagation d'un virus dans une population donnée

---

## 📋 PARTIE 1 : ALGORITHME DE RECHERCHE - LES TROIS SCÉNARIOS

L'algorithme de recherche identifie trois scénarios possibles basés sur les tranches d'âge et leurs taux de contamination respectifs.

### Scénario 1 : Population Jeune (5-10 ans)

**Caractéristiques :**
- **Taux de contamination :** 3%
- **Niveau de risque :** FAIBLE
- **Population cible :** Enfants en âge scolaire primaire

**Actions concrètes :**
1. Surveillance légère dans les écoles
2. Programmes de prévention basiques (lavage des mains, distanciation)
3. Information et sensibilisation des parents
4. Pas de mesures restrictives majeures nécessaires

**Justification scientifique :**  
Le faible taux de contamination (3%) suggère que cette tranche d'âge est moins vulnérable au virus, permettant des mesures préventives légères sans perturbation majeure de la scolarité.

---

### Scénario 2 : Population Adolescente/Jeune Adulte (12-20 ans)

**Caractéristiques :**
- **Taux de contamination :** 5%
- **Niveau de risque :** MODÉRÉ
- **Population cible :** Collégiens, lycéens, étudiants

**Actions concrètes :**
1. Surveillance accrue dans les établissements d'enseignement
2. Campagnes de sensibilisation ciblées
3. Programme de vaccination ciblée
4. Dépistage régulier dans les établissements scolaires
5. Protocoles sanitaires renforcés

**Justification scientifique :**  
Avec un taux de 5%, cette population présente un risque modéré nécessitant des interventions plus structurées, particulièrement dans les lieux de rassemblement comme les écoles et universités.

---

### Scénario 3 : Population Adulte Active (25-50 ans)

**Caractéristiques :**
- **Taux de contamination :** 15%
- **Niveau de risque :** ÉLEVÉ
- **Population cible :** Population active, parents

**Actions concrètes :**
1. Mesures sanitaires renforcées sur les lieux de travail
2. Dépistage systématique et régulier
3. Isolement strict des cas positifs
4. Traitement prioritaire des cas confirmés
5. Télétravail recommandé quand possible
6. Restriction des déplacements non essentiels

**Justification scientifique :**  
Le taux élevé de 15% indique une forte vulnérabilité de cette tranche d'âge, nécessitant des mesures sanitaires strictes pour éviter la propagation massive, particulièrement dans les milieux professionnels.

---

## 🌳 PARTIE 2 : ARBRE DE DÉCISION

### Description du Modèle

L'arbre de décision est un outil d'intelligence artificielle qui permet de classifier les individus selon leur âge et de déterminer automatiquement les mesures appropriées.

### Structure Hiérarchique

```
                    ┌─────────────────┐
                    │   POPULATION    │
                    │    (RACINE)     │
                    └────────┬────────┘
                             │
            ┌────────────────┼────────────────┐
            │                │                │
            ▼                ▼                ▼
     ┌──────────┐     ┌──────────┐     ┌──────────┐
     │ 5-10 ans │     │12-20 ans │     │25-50 ans │
     │  Risque  │     │  Risque  │     │  Risque  │
     │    3%    │     │    5%    │     │   15%    │
     └─────┬────┘     └─────┬────┘     └─────┬────┘
           │                │                │
      ┌────┴────┐      ┌────┴────┐      ┌────┴────┐
      │         │      │         │      │         │
      ▼         ▼      ▼         ▼      ▼         ▼
   Exposé    Sain   Exposé    Sain   Exposé    Sain
   (3%)     (97%)   (5%)     (95%)   (15%)    (85%)
```

### Fonctionnement de l'Algorithme

**Étape 1 - Entrée :** L'âge d'un individu  
**Étape 2 - Classification :** Détermination de la tranche d'âge  
**Étape 3 - Évaluation :** Calcul du risque d'exposition  
**Étape 4 - Décision :** Attribution des actions recommandées  
**Étape 5 - Sortie :** Liste des mesures à appliquer

### Actions au Niveau des Racines (Branches Principales)

#### Racine 1 : Tranche 5-10 ans
- ✅ Prévention légère
- ✅ Sensibilisation familiale
- ✅ Surveillance non-invasive

#### Racine 2 : Tranche 12-20 ans
- ✅ Prévention renforcée
- ✅ Vaccination ciblée
- ✅ Dépistage périodique
- ✅ Campagnes éducatives

#### Racine 3 : Tranche 25-50 ans
- ✅ Mesures strictes
- ✅ Dépistage systématique
- ✅ Isolement obligatoire
- ✅ Suivi médical rapproché
- ✅ Adaptation du travail

---

## 💻 PARTIE 3 : PROGRAMME PYTHON

### Vue d'Ensemble

Le programme Python implémente un système complet de simulation et d'analyse de la propagation virale en utilisant des bibliothèques spécialisées pour le traitement de données et la visualisation.

### Architecture du Programme

```python
┌─────────────────────────────────────┐
│   BIBLIOTHÈQUES UTILISÉES           │
├─────────────────────────────────────┤
│ • pandas : Manipulation de données  │
│ • matplotlib : Visualisation        │
└─────────────────────────────────────┘
                  │
                  ▼
┌─────────────────────────────────────┐
│   DONNÉES DE RÉFÉRENCE              │
├─────────────────────────────────────┤
│ • TAUX_CONTAMINATION : dict         │
│ • ACTIONS_RECOMMANDEES : dict       │
└─────────────────────────────────────┘
                  │
                  ▼
┌─────────────────────────────────────┐
│   CLASSE SimulateurVirus            │
├─────────────────────────────────────┤
│ • calculer_exposition()             │
│ • afficher_resultats()              │
│ • generer_graphique()               │
│ • exporter_csv()                    │
└─────────────────────────────────────┘
                  │
                  ▼
┌─────────────────────────────────────┐
│   CLASSE ArbreDecision              │
├─────────────────────────────────────┤
│ • evaluer_risque(age)               │
│ • afficher_arbre()                  │
└─────────────────────────────────────┘
                  │
                  ▼
┌─────────────────────────────────────┐
│   FONCTION PRINCIPALE main()        │
└─────────────────────────────────────┘
```

### Bibliothèques de Recherche Utilisées

#### 1. Pandas (Recherche et Manipulation de Données)
```python
import pandas as pd
```
**Utilisation :**
- Structuration des données en tableaux (DataFrames)
- Exportation des résultats en format CSV
- Manipulation efficace de grandes quantités de données

**Dans le projet :**
```python
df = pd.DataFrame(data)
df.to_csv('resultats_virus.csv')
```

#### 2. Matplotlib (Recherche Visuelle et Analyse Graphique)
```python
import matplotlib.pyplot as plt
```
**Utilisation :**
- Création de graphiques comparatifs
- Visualisation des taux de contamination
- Représentation graphique des distributions

**Dans le projet :**
- Graphique à barres comparant exposés vs sains
- Graphique des taux de contamination par tranche

### Fonctionnalités Clés

#### Fonction 1 : Calcul de l'Exposition
```python
def calculer_exposition(self):
    for tranche, pop_totale in self.population.items():
        taux = TAUX_CONTAMINATION.get(tranche, 0)
        nb_exposes = int(pop_totale * taux)
        # Stockage des résultats
```

**Algorithme :**
1. Parcours de chaque tranche d'âge
2. Récupération du taux de contamination
3. Calcul : Nombre exposés = Population × Taux
4. Stockage des résultats avec les actions associées

#### Fonction 2 : Arbre de Décision
```python
def evaluer_risque(age):
    if 5 <= age <= 10:
        tranche = "5-10 ans"
    elif 12 <= age <= 20:
        tranche = "12-20 ans"
    elif 25 <= age <= 50:
        tranche = "25-50 ans"
    # Retourne (tranche, taux, actions)
```

**Logique de décision :**
- Conditions imbriquées pour classifier l'âge
- Recherche des données associées dans les dictionnaires
- Retour des informations pertinentes

---

## 📊 RÉSULTATS DE LA SIMULATION

### Données d'Exemple

**Population testée :**
- 5-10 ans : 1000 personnes
- 12-20 ans : 1500 personnes
- 25-50 ans : 2000 personnes
- **TOTAL : 4500 personnes**

### Résultats Calculés

| Tranche d'âge | Population | Taux | Exposés | Sains |
|---------------|------------|------|---------|-------|
| 5-10 ans      | 1000       | 3%   | 30      | 970   |
| 12-20 ans     | 1500       | 5%   | 75      | 1425  |
| 25-50 ans     | 2000       | 15%  | 300     | 1700  |
| **TOTAL**     | **4500**   | **9%** | **405** | **4095** |

### Analyse des Résultats

**Observations principales :**

1. **Concentration du risque :** 74% des cas exposés (300/405) se trouvent dans la tranche 25-50 ans, bien qu'elle ne représente que 44% de la population totale.

2. **Protection de la jeunesse :** Les enfants (5-10 ans) représentent seulement 7% des exposés (30/405) malgré 22% de la population.

3. **Taux global :** 9% de la population totale est exposée, nécessitant une stratégie ciblée plutôt qu'une approche uniforme.

**Recommandations stratégiques :**
- Concentrer 70% des ressources sur la tranche 25-50 ans
- Maintenir une surveillance préventive pour les 12-20 ans
- Assurer une protection de base pour les 5-10 ans

---

## 🎯 CONCLUSION

### Réalisation des Objectifs

✅ **Partie 1 :** Trois scénarios définis avec algorithme de recherche par classification  
✅ **Partie 2 :** Arbre de décision conçu avec racines et actions concrètes  
✅ **Partie 3 :** Programme Python fonctionnel avec bibliothèques de recherche

### Apport de l'Intelligence Artificielle

Ce projet démontre comment l'IA peut aider à :
- **Automatiser** la classification des populations à risque
- **Optimiser** l'allocation des ressources sanitaires
- **Prédire** l'impact d'un virus sur différents groupes
- **Visualiser** des données complexes pour faciliter la prise de décision

### Perspectives d'Amélioration

1. **Machine Learning :** Entraîner un modèle sur des données réelles de propagation
2. **Simulation temporelle :** Intégrer l'évolution dans le temps
3. **Modèles prédictifs avancés :** Utiliser des réseaux de neurones pour des prédictions plus précises
4. **Interface utilisateur :** Développer une application web interactive
5. **Analyse géographique :** Intégrer la dimension spatiale de la propagation

---

## 📚 RÉFÉRENCES TECHNIQUES

### Fichiers Produits
- `propagation_virus.py` - Programme principal (interactif)
- `demo_propagation_virus.py` - Version démo (automatique)
- `resultats_virus.csv` - Données exportées
- `resultats_propagation.png` - Visualisations graphiques
- `GUIDE_EXPLICATIF.md` - Documentation complète

### Technologies Utilisées
- **Langage :** Python 3.x
- **Bibliothèques :** pandas, matplotlib
- **Paradigme :** Programmation orientée objet
- **IA :** Arbre de décision, Classification

---

**Projet réalisé dans le cadre de l'apprentissage de l'Intelligence Artificielle**  
**Date de réalisation :** Février 2026
