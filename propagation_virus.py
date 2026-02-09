

import random
import pandas as pd
import matplotlib.pyplot as plt

# ============================================
# PARTIE 1: DÉFINITION DES PARAMÈTRES
# ============================================

# Taux de contamination par tranche d'âge
TAUX_CONTAMINATION = {
    "5-10 ans": 0.03,    # 3%
    "12-20 ans": 0.05,   # 5%
    "25-50 ans": 0.15    # 15%
}

# Actions recommandées par niveau de risque
ACTIONS_RECOMMANDEES = {
    "5-10 ans": [
        "Surveillance légère",
        "Prévention basique à l'école",
        "Information aux parents"
    ],
    "12-20 ans": [
        "Surveillance accrue",
        "Campagnes de sensibilisation",
        "Vaccination ciblée",
        "Dépistage dans les établissements scolaires"
    ],
    "25-50 ans": [
        "Mesures sanitaires renforcées",
        "Dépistage systématique",
        "Isolement des cas positifs",
        "Traitement prioritaire",
        "Télétravail recommandé"
    ]
}


# ============================================
# PARTIE 2: CLASSE POUR LA SIMULATION
# ============================================

class SimulateurVirus:
    """Classe pour simuler la propagation du virus"""
    
    def __init__(self, population_dict):
        """
        Initialise le simulateur
        
        Args:
            population_dict: dictionnaire avec les populations par tranche
                            exemple: {"5-10 ans": 1000, "12-20 ans": 1500, ...}
        """
        self.population = population_dict
        self.resultats = {}
    
    def calculer_exposition(self):
        """Calcule le nombre de personnes exposées par tranche d'âge"""
        for tranche, pop_totale in self.population.items():
            taux = TAUX_CONTAMINATION.get(tranche, 0)
            nb_exposes = int(pop_totale * taux)
            
            self.resultats[tranche] = {
                "population_totale": pop_totale,
                "taux_contamination": taux * 100,  # en pourcentage
                "nombre_exposes": nb_exposes,
                "nombre_sains": pop_totale - nb_exposes,
                "actions": ACTIONS_RECOMMANDEES.get(tranche, [])
            }
        
        return self.resultats
    
    def afficher_resultats(self):
        """Affiche les résultats de la simulation"""
        print("\n" + "="*70)
        print("RÉSULTATS DE LA SIMULATION - PROPAGATION DU VIRUS")
        print("="*70 + "\n")
        
        total_population = 0
        total_exposes = 0
        
        for tranche, donnees in self.resultats.items():
            print(f" TRANCHE D'ÂGE: {tranche}")
            print(f"   Population totale: {donnees['population_totale']}")
            print(f"   Taux de contamination: {donnees['taux_contamination']}%")
            print(f"    Nombre exposés: {donnees['nombre_exposes']}")
            print(f"    Nombre sains: {donnees['nombre_sains']}")
            print(f"\n    ACTIONS RECOMMANDÉES:")
            for action in donnees['actions']:
                print(f"      • {action}")
            print("\n" + "-"*70 + "\n")
            
            total_population += donnees['population_totale']
            total_exposes += donnees['nombre_exposes']
        
        print("="*70)
        print(f"TOTAL GÉNÉRAL:")
        print(f"   Population totale: {total_population}")
        print(f"   Total exposés: {total_exposes}")
        print(f"   Taux global: {(total_exposes/total_population)*100:.2f}%")
        print("="*70 + "\n")
    
    def generer_graphique(self):
        """Génère un graphique des résultats"""
        tranches = list(self.resultats.keys())
        exposes = [self.resultats[t]["nombre_exposes"] for t in tranches]
        sains = [self.resultats[t]["nombre_sains"] for t in tranches]
        
        # Création du graphique
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
        
        # Graphique 1: Comparaison exposés vs sains
        x = range(len(tranches))
        largeur = 0.35
        
        ax1.bar([i - largeur/2 for i in x], exposes, largeur, 
                label='Exposés', color='#ff6b6b')
        ax1.bar([i + largeur/2 for i in x], sains, largeur, 
                label='Sains', color='#51cf66')
        
        ax1.set_xlabel('Tranche d\'âge')
        ax1.set_ylabel('Nombre de personnes')
        ax1.set_title('Distribution: Exposés vs Sains par tranche d\'âge')
        ax1.set_xticks(x)
        ax1.set_xticklabels(tranches)
        ax1.legend()
        ax1.grid(axis='y', alpha=0.3)
        
        # Graphique 2: Taux de contamination
        taux = [self.resultats[t]["taux_contamination"] for t in tranches]
        colors = ['#ffd43b', '#ff922b', '#ff6b6b']
        
        ax2.bar(tranches, taux, color=colors)
        ax2.set_xlabel('Tranche d\'âge')
        ax2.set_ylabel('Taux de contamination (%)')
        ax2.set_title('Taux de contamination par tranche d\'âge')
        ax2.grid(axis='y', alpha=0.3)
        
        # Ajout des valeurs sur les barres
        for i, v in enumerate(taux):
            ax2.text(i, v + 0.3, f'{v}%', ha='center', va='bottom', fontweight='bold')
        
        plt.tight_layout()
        plt.savefig('resultats_propagation.png', dpi=300, bbox_inches='tight')
        print("Graphique sauvegardé: resultats_propagation.png\n")
        plt.close()
    
    def exporter_csv(self):
        """Exporte les résultats en CSV"""
        data = []
        for tranche, donnees in self.resultats.items():
            data.append({
                "Tranche d'âge": tranche,
                "Population totale": donnees["population_totale"],
                "Taux (%)": donnees["taux_contamination"],
                "Nombre exposés": donnees["nombre_exposes"],
                "Nombre sains": donnees["nombre_sains"]
            })
        
        df = pd.DataFrame(data)
        df.to_csv('resultats_virus.csv', index=False, encoding='utf-8')
        print(" Données exportées: resultats_virus.csv\n")


# ============================================
# PARTIE 3: ARBRE DE DÉCISION
# ============================================

class ArbreDecision:
    """Classe représentant l'arbre de décision"""
    
    @staticmethod
    def evaluer_risque(age):
        """
        Évalue le niveau de risque selon l'âge
        
        Args:
            age: âge de la personne
            
        Returns:
            tuple: (tranche d'âge, taux de risque, actions)
        """
        if 5 <= age <= 10:
            tranche = "5-10 ans"
        elif 12 <= age <= 20:
            tranche = "12-20 ans"
        elif 25 <= age <= 50:
            tranche = "25-50 ans"
        else:
            return ("Hors catégorie", 0, ["Pas de données disponibles"])
        
        taux = TAUX_CONTAMINATION[tranche]
        actions = ACTIONS_RECOMMANDEES[tranche]
        
        return (tranche, taux * 100, actions)
    
    @staticmethod
    def afficher_arbre():
        """Affiche la structure de l'arbre de décision"""
        print("\n" + "="*70)
        print("ARBRE DE DÉCISION - PROPAGATION DU VIRUS")
        print("="*70 + "\n")
        print("""
                        POPULATION
                             |
            ┌────────────────┼────────────────┐
            |                |                |
        5-10 ans         12-20 ans        25-50 ans
       (Risque: 3%)     (Risque: 5%)     (Risque: 15%)
            |                |                |
        ┌───┴───┐        ┌───┴───┐        ┌───┴───┐
     Exposé   Sain     Exposé   Sain     Exposé   Sain
        |                |                |
     ACTIONS          ACTIONS          ACTIONS
        """)
        
        for tranche, actions in ACTIONS_RECOMMANDEES.items():
            print(f"\n {tranche}:")
            for action in actions:
                print(f"   • {action}")
        
        print("\n" + "="*70 + "\n")


# ============================================
# PARTIE 4: PROGRAMME PRINCIPAL
# ============================================

def main():
    """Fonction principale du programme"""
    
    print("\n" + " " * 20)
    print("PROGRAMME DE SIMULATION - PROPAGATION DU VIRUS")
    print(" " * 20 + "\n")
    
    # 1. Afficher l'arbre de décision
    ArbreDecision.afficher_arbre()
    
    # 2. Demander les données de population
    print(" SAISIE DES DONNÉES DE POPULATION\n")
    
    # Vous pouvez modifier ces valeurs selon vos besoins
    population = {
        "5-10 ans": int(input("Population 5-10 ans: ") or 1000),
        "12-20 ans": int(input("Population 12-20 ans: ") or 1500),
        "25-50 ans": int(input("Population 25-50 ans: ") or 2000)
    }
    
    # 3. Créer le simulateur et lancer la simulation
    simulateur = SimulateurVirus(population)
    simulateur.calculer_exposition()
    
    # 4. Afficher les résultats
    simulateur.afficher_resultats()
    
    # 5. Générer le graphique
    simulateur.generer_graphique()
    
    # 6. Exporter les données
    simulateur.exporter_csv()
    
    # 7. Test de l'arbre de décision pour un individu
    print("\n" + "="*70)
    print("TEST ARBRE DE DÉCISION - ÉVALUATION INDIVIDUELLE")
    print("="*70 + "\n")
    
    age_test = int(input("Entrez un âge pour tester l'arbre de décision: ") or 15)
    tranche, taux, actions = ArbreDecision.evaluer_risque(age_test)
    
    print(f"\n👤 Personne de {age_test} ans:")
    print(f"   Catégorie: {tranche}")
    print(f"   Risque: {taux}%")
    print(f"   Actions recommandées:")
    for action in actions:
        print(f"      • {action}")
    
    print("\n Programme terminé avec succès!\n")


# ============================================
# POINT D'ENTRÉE DU PROGRAMME
# ============================================

if __name__ == "__main__":
    main()
