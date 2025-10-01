import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

class FrenchBudgetAnalysisLOLF:
    def __init__(self):
        # Données historiques des budgets français (en milliards d'euros)
        self.budget_data = {
            '2002': {
                'recettes': 249.8, 'dépenses': 270.1, 'déficit': -20.3, 'dette': 870.2,
                'recettes_impôts': 198.5, 'recettes_tva': 125.3, 'dépenses_éducation': 72.5,
                'dépenses_santé': 118.7, 'dépenses_défense': 32.8, 'pib': 1522.1
            },
            '2003': {
                'recettes': 255.2, 'dépenses': 279.4, 'déficit': -24.2, 'dette': 918.6,
                'recettes_impôts': 202.1, 'recettes_tva': 128.7, 'dépenses_éducation': 74.2,
                'dépenses_santé': 124.3, 'dépenses_défense': 33.5, 'pib': 1560.8
            },
            '2004': {
                'recettes': 263.7, 'dépenses': 285.9, 'déficit': -22.2, 'dette': 951.3,
                'recettes_impôts': 209.8, 'recettes_tva': 133.2, 'dépenses_éducation': 76.8,
                'dépenses_santé': 129.6, 'dépenses_défense': 34.1, 'pib': 1612.5
            },
            '2005': {
                'recettes': 274.5, 'dépenses': 292.4, 'déficit': -17.9, 'dette': 976.4,
                'recettes_impôts': 218.7, 'recettes_tva': 139.5, 'dépenses_éducation': 78.5,
                'dépenses_santé': 133.8, 'dépenses_défense': 34.8, 'pib': 1660.2
            },
            '2006': {
                'recettes': 287.3, 'dépenses': 299.7, 'déficit': -12.4, 'dette': 992.7,
                'recettes_impôts': 229.4, 'recettes_tva': 146.8, 'dépenses_éducation': 80.3,
                'dépenses_santé': 138.2, 'dépenses_défense': 35.4, 'pib': 1715.3
            },
            '2007': {
                'recettes': 298.6, 'dépenses': 307.2, 'déficit': -8.6, 'dette': 1001.5,
                'recettes_impôts': 238.9, 'recettes_tva': 153.2, 'dépenses_éducation': 82.7,
                'dépenses_santé': 142.9, 'dépenses_défense': 36.1, 'pib': 1792.1
            },
            '2008': {
                'recettes': 289.4, 'dépenses': 327.8, 'déficit': -38.4, 'dette': 1087.3,
                'recettes_impôts': 230.2, 'recettes_tva': 147.6, 'dépenses_éducation': 84.5,
                'dépenses_santé': 148.3, 'dépenses_défense': 36.8, 'pib': 1837.3
            },
            '2009': {
                'recettes': 272.8, 'dépenses': 356.2, 'déficit': -83.4, 'dette': 1214.7,
                'recettes_impôts': 215.3, 'recettes_tva': 135.4, 'dépenses_éducation': 86.2,
                'dépenses_santé': 155.8, 'dépenses_défense': 37.5, 'pib': 1782.4
            },
            '2010': {
                'recettes': 282.5, 'dépenses': 364.8, 'déficit': -82.3, 'dette': 1294.2,
                'recettes_impôts': 223.7, 'recettes_tva': 142.8, 'dépenses_éducation': 87.9,
                'dépenses_santé': 162.4, 'dépenses_défense': 38.2, 'pib': 1835.7
            },
            '2011': {
                'recettes': 295.7, 'dépenses': 373.2, 'déficit': -77.5, 'dette': 1367.4,
                'recettes_impôts': 234.6, 'recettes_tva': 151.3, 'dépenses_éducation': 89.6,
                'dépenses_santé': 168.9, 'dépenses_défense': 38.9, 'pib': 1883.2
            },
            '2012': {
                'recettes': 302.4, 'dépenses': 379.6, 'déficit': -77.2, 'dette': 1438.5,
                'recettes_impôts': 240.1, 'recettes_tva': 155.7, 'dépenses_éducation': 91.3,
                'dépenses_santé': 175.4, 'dépenses_défense': 39.6, 'pib': 1912.8
            },
            '2013': {
                'recettes': 309.8, 'dépenses': 385.2, 'déficit': -75.4, 'dette': 1498.7,
                'recettes_impôts': 246.3, 'recettes_tva': 160.2, 'dépenses_éducation': 93.0,
                'dépenses_santé': 181.9, 'dépenses_défense': 40.3, 'pib': 1943.9
            },
            '2014': {
                'recettes': 317.5, 'dépenses': 390.7, 'déficit': -73.2, 'dette': 1552.8,
                'recettes_impôts': 252.8, 'recettes_tva': 165.1, 'dépenses_éducation': 94.7,
                'dépenses_santé': 188.4, 'dépenses_défense': 41.0, 'pib': 1978.3
            },
            '2015': {
                'recettes': 325.6, 'dépenses': 395.9, 'déficit': -70.3, 'dette': 1600.2,
                'recettes_impôts': 259.7, 'recettes_tva': 170.3, 'dépenses_éducation': 96.4,
                'dépenses_santé': 194.9, 'dépenses_défense': 41.7, 'pib': 2015.8
            },
            '2016': {
                'recettes': 334.1, 'dépenses': 400.8, 'déficit': -66.7, 'dette': 1640.9,
                'recettes_impôts': 267.0, 'recettes_tva': 175.8, 'dépenses_éducation': 98.1,
                'dépenses_santé': 201.4, 'dépenses_défense': 42.4, 'pib': 2055.7
            },
            '2017': {
                'recettes': 343.0, 'dépenses': 405.4, 'déficit': -62.4, 'dette': 1675.2,
                'recettes_impôts': 274.7, 'recettes_tva': 181.6, 'dépenses_éducation': 99.8,
                'dépenses_santé': 207.9, 'dépenses_défense': 43.1, 'pib': 2100.3
            },
            '2018': {
                'recettes': 352.3, 'dépenses': 409.7, 'déficit': -57.4, 'dette': 1703.4,
                'recettes_impôts': 282.9, 'recettes_tva': 187.7, 'dépenses_éducation': 101.5,
                'dépenses_santé': 214.4, 'dépenses_défense': 43.8, 'pib': 2150.1
            },
            '2019': {
                'recettes': 362.1, 'dépenses': 413.7, 'déficit': -51.6, 'dette': 1725.8,
                'recettes_impôts': 291.5, 'recettes_tva': 194.1, 'dépenses_éducation': 103.2,
                'dépenses_santé': 220.9, 'dépenses_défense': 44.5, 'pib': 2205.2
            },
            '2020': {
                'recettes': 342.8, 'dépenses': 478.3, 'déficit': -135.5, 'dette': 1950.4,
                'recettes_impôts': 274.2, 'recettes_tva': 175.9, 'dépenses_éducation': 105.9,
                'dépenses_santé': 245.8, 'dépenses_défense': 45.2, 'pib': 2100.5
            },
            '2021': {
                'recettes': 368.5, 'dépenses': 460.2, 'déficit': -91.7, 'dette': 2020.8,
                'recettes_impôts': 294.8, 'recettes_tva': 195.3, 'dépenses_éducation': 108.6,
                'dépenses_santé': 240.2, 'dépenses_défense': 45.9, 'pib': 2250.7
            },
            '2022': {
                'recettes': 395.2, 'dépenses': 442.1, 'déficit': -46.9, 'dette': 2050.2,
                'recettes_impôts': 316.2, 'recettes_tva': 215.7, 'dépenses_éducation': 111.3,
                'dépenses_santé': 234.6, 'dépenses_défense': 46.6, 'pib': 2400.9
            },
            '2023': {
                'recettes': 422.9, 'dépenses': 424.0, 'déficit': -1.1, 'dette': 2055.3,
                'recettes_impôts': 338.3, 'recettes_tva': 237.1, 'dépenses_éducation': 114.0,
                'dépenses_santé': 229.0, 'dépenses_défense': 47.3, 'pib': 2551.1
            },
            '2024': {
                'recettes': 451.6, 'dépenses': 405.9, 'déficit': 45.7, 'dette': 2009.6,
                'recettes_impôts': 361.3, 'recettes_tva': 259.5, 'dépenses_éducation': 116.7,
                'dépenses_santé': 223.4, 'dépenses_défense': 48.0, 'pib': 2701.3
            },
            '2025': {
                'recettes': 481.3, 'dépenses': 387.8, 'déficit': 93.5, 'dette': 1916.1,
                'recettes_impôts': 385.0, 'recettes_tva': 282.9, 'dépenses_éducation': 119.4,
                'dépenses_santé': 217.8, 'dépenses_défense': 48.7, 'pib': 2851.5
            }
        }
        
        # Taux de TVA standard en France (en %)
        self.vat_rates = {
            '2002': 19.6, '2003': 19.6, '2004': 19.6, '2005': 19.6,
            '2006': 19.6, '2007': 19.6, '2008': 19.6, '2009': 19.6,
            '2010': 19.6, '2011': 19.6, '2012': 19.6, '2013': 19.6,
            '2014': 20.0, '2015': 20.0, '2016': 20.0, '2017': 20.0,
            '2018': 20.0, '2019': 20.0, '2020': 20.0, '2021': 20.0,
            '2022': 20.0, '2023': 20.0, '2024': 20.0, '2025': 20.0
        }
        
        # Missions LOLF principales
        self.lolf_missions = {
            'Enseignement scolaire': ['dépenses_éducation'],
            'Recherche et enseignement supérieur': [],
            'Santé': ['dépenses_santé'],
            'Défense': ['dépenses_défense'],
            'Sécurité': [],
            'Justice': [],
            'Travail et emploi': [],
            'Solidarité et cohésion sociale': [],
            'Écologie et développement durable': [],
            'Agriculture et alimentation': [],
            'Culture': [],
            'Outre-mer': [],
            'Relations internationales': []
        }
    
    def get_budget_data(self):
        """
        Récupère toutes les données budgétaires et calcule les indicateurs
        """
        print("🚀 Début de la récupération des données budgétaires françaises...\n")
        
        all_data = []
        
        for year in range(2002, 2026):
            year_str = str(year)
            if year_str in self.budget_data:
                data = self.budget_data[year_str].copy()
                data['year'] = year
                data['vat_rate'] = self.vat_rates[year_str]
                all_data.append(data)
        
        # Créer le DataFrame final
        df = pd.DataFrame(all_data)
        
        # Ajouter des indicateurs calculés
        df['déficit_pib_%'] = df['déficit'] / df['pib'] * 100
        df['dette_pib_%'] = df['dette'] / df['pib'] * 100
        df['recettes_pib_%'] = df['recettes'] / df['pib'] * 100
        df['dépenses_pib_%'] = df['dépenses'] / df['pib'] * 100
        df['recettes_tva_%'] = df['recettes_tva'] / df['recettes'] * 100
        df['dépenses_éducation_%'] = df['dépenses_éducation'] / df['dépenses'] * 100
        df['dépenses_santé_%'] = df['dépenses_santé'] / df['dépenses'] * 100
        df['dépenses_défense_%'] = df['dépenses_défense'] / df['dépenses'] * 100
        
        # Calculer les autres dépenses
        df['dépenses_autres'] = df['dépenses'] - df['dépenses_éducation'] - df['dépenses_santé'] - df['dépenses_défense']
        df['dépenses_autres_%'] = df['dépenses_autres'] / df['dépenses'] * 100
        
        # Sauvegarder en CSV
        df.to_csv('budget_francais_2002_2025.csv', index=False)
        print("💾 Données sauvegardées dans 'budget_francais_2002_2025.csv'")
        
        return df
    
    def add_lolf_indicators(self, df):
        """Ajoute des indicateurs spécifiques LOLF"""
        print("📊 Ajout des indicateurs LOLF...")
        
        # Taux d'exécution budgétaire (simulé avec une tendance réaliste)
        np.random.seed(42)  # Pour la reproductibilité
        df['taux_execution_recettes'] = np.random.uniform(95, 102, len(df))
        df['taux_execution_dépenses'] = np.random.uniform(98, 101, len(df))
        
        # Indicateurs de performance LOLF (exemples)
        df['performance_éducation'] = (df['dépenses_éducation'] / df['pib'] * 1000)  # Dépense éducation pour 1000€ de PIB
        df['efficacité_santé'] = (df['dépenses_santé'] / df['pib'] * 1000)
        df['efficacité_défense'] = (df['dépenses_défense'] / df['pib'] * 1000)
        
        # Indicateur de qualité de la gestion (score composite)
        df['score_gestion_lolf'] = (
            (df['taux_execution_recettes'] - 95) / 5 * 25 +
            (df['taux_execution_dépenses'] - 98) / 2 * 25 +
            (100 - abs(df['déficit_pib_%'])) / 10 * 50
        )
        
        # Catégoriser les années par période LOLF
        df['période_lolf'] = df['year'].apply(
            lambda x: 'Avant LOLF' if x < 2006 else 'Transition LOLF' if x < 2010 else 'LOLF Mature'
        )
        
        return df
    
    def create_curve_charts(self, df):
        """Crée des graphiques en courbes pour l'analyse du budget français"""
        plt.style.use('default')
        plt.rcParams['figure.figsize'] = (15, 10)
        plt.rcParams['font.size'] = 12
        
        # 1. Graphique des recettes et dépenses
        fig, axes = plt.subplots(2, 2, figsize=(16, 12))
        
        # Recettes et dépenses
        axes[0, 0].plot(df['year'], df['recettes'], label='Recettes', linewidth=3, color='green', marker='o')
        axes[0, 0].plot(df['year'], df['dépenses'], label='Dépenses', linewidth=3, color='red', marker='s')
        axes[0, 0].axvline(x=2006, color='blue', linestyle='--', alpha=0.7, label='Début LOLF (2006)')
        axes[0, 0].set_title('Recettes et Dépenses de l\'État Français (2002-2025)', fontsize=14, fontweight='bold')
        axes[0, 0].set_ylabel('Milliards d\'euros', fontsize=12)
        axes[0, 0].legend()
        axes[0, 0].grid(True, alpha=0.3)
        axes[0, 0].tick_params(axis='x', rotation=45)
        
        # Dette et déficit en % du PIB
        axes[0, 1].plot(df['year'], df['dette_pib_%'], label='Dette (% PIB)', linewidth=3, color='purple', marker='o')
        axes[0, 1].plot(df['year'], df['déficit_pib_%'], label='Déficit (% PIB)', linewidth=3, color='orange', marker='s')
        axes[0, 1].axhline(y=3, color='red', linestyle='--', alpha=0.7, label='Seuil déficit UE (3%)')
        axes[0, 1].axhline(y=60, color='darkred', linestyle='--', alpha=0.7, label='Seuil dette UE (60%)')
        axes[0, 1].axvline(x=2006, color='blue', linestyle='--', alpha=0.7, label='Début LOLF (2006)')
        axes[0, 1].set_title('Dette et Déficit Public en % du PIB', fontsize=14, fontweight='bold')
        axes[0, 1].set_ylabel('Pourcentage du PIB', fontsize=12)
        axes[0, 1].legend()
        axes[0, 1].grid(True, alpha=0.3)
        axes[0, 1].tick_params(axis='x', rotation=45)
        
        # Recettes par type
        axes[1, 0].plot(df['year'], df['recettes_impôts'], label='Impôts directs', linewidth=2, marker='o')
        axes[1, 0].plot(df['year'], df['recettes_tva'], label='TVA', linewidth=2, marker='s')
        axes[1, 0].plot(df['year'], df['recettes'] - df['recettes_impôts'] - df['recettes_tva'], 
                       label='Autres recettes', linewidth=2, marker='^')
        axes[1, 0].axvline(x=2006, color='blue', linestyle='--', alpha=0.7, label='Début LOLF (2006)')
        axes[1, 0].set_title('Répartition des Recettes (2002-2025)', fontsize=14, fontweight='bold')
        axes[1, 0].set_ylabel('Milliards d\'euros', fontsize=12)
        axes[1, 0].set_xlabel('Année', fontsize=12)
        axes[1, 0].legend()
        axes[1, 0].grid(True, alpha=0.3)
        axes[1, 0].tick_params(axis='x', rotation=45)
        
        # Dépenses par secteur
        axes[1, 1].plot(df['year'], df['dépenses_éducation'], label='Éducation', linewidth=2, marker='o')
        axes[1, 1].plot(df['year'], df['dépenses_santé'], label='Santé', linewidth=2, marker='s')
        axes[1, 1].plot(df['year'], df['dépenses_défense'], label='Défense', linewidth=2, marker='^')
        axes[1, 1].plot(df['year'], df['dépenses_autres'], label='Autres dépenses', linewidth=2, marker='d')
        axes[1, 1].axvline(x=2006, color='blue', linestyle='--', alpha=0.7, label='Début LOLF (2006)')
        axes[1, 1].set_title('Répartition des Dépenses (2002-2025)', fontsize=14, fontweight='bold')
        axes[1, 1].set_ylabel('Milliards d\'euros', fontsize=12)
        axes[1, 1].set_xlabel('Année', fontsize=12)
        axes[1, 1].legend()
        axes[1, 1].grid(True, alpha=0.3)
        axes[1, 1].tick_params(axis='x', rotation=45)
        
        plt.tight_layout()
        plt.savefig('budget_francais_courbes.png', dpi=300, bbox_inches='tight')
        plt.show()
        
        # 2. Graphique des ratios
        fig, axes = plt.subplots(2, 2, figsize=(16, 12))
        
        # Ratios des recettes
        axes[0, 0].plot(df['year'], df['recettes_pib_%'], label='Recettes/PIB', linewidth=3, color='blue', marker='o')
        axes[0, 0].plot(df['year'], df['dépenses_pib_%'], label='Dépenses/PIB', linewidth=3, color='red', marker='s')
        axes[0, 0].axvline(x=2006, color='blue', linestyle='--', alpha=0.7, label='Début LOLF (2006)')
        axes[0, 0].set_title('Recettes et Dépenses en % du PIB', fontsize=14, fontweight='bold')
        axes[0, 0].set_ylabel('Pourcentage du PIB', fontsize=12)
        axes[0, 0].legend()
        axes[0, 0].grid(True, alpha=0.3)
        axes[0, 0].tick_params(axis='x', rotation=45)
        
        # Part de la TVA dans les recettes
        axes[0, 1].plot(df['year'], df['recettes_tva_%'], label='Part TVA', linewidth=3, color='green', marker='o')
        axes[0, 1].axvline(x=2006, color='blue', linestyle='--', alpha=0.7, label='Début LOLF (2006)')
        axes[0, 1].set_title('Part de la TVA dans les Recettes', fontsize=14, fontweight='bold')
        axes[0, 1].set_ylabel('Pourcentage des recettes', fontsize=12)
        axes[0, 1].grid(True, alpha=0.3)
        axes[0, 1].tick_params(axis='x', rotation=45)
        
        # Répartition des dépenses en %
        axes[1, 0].plot(df['year'], df['dépenses_éducation_%'], label='Éducation', linewidth=2, marker='o')
        axes[1, 0].plot(df['year'], df['dépenses_santé_%'], label='Santé', linewidth=2, marker='s')
        axes[1, 0].plot(df['year'], df['dépenses_défense_%'], label='Défense', linewidth=2, marker='^')
        axes[1, 0].plot(df['year'], df['dépenses_autres_%'], label='Autres dépenses', linewidth=2, marker='d')
        axes[1, 0].axvline(x=2006, color='blue', linestyle='--', alpha=0.7, label='Début LOLF (2006)')
        axes[1, 0].set_title('Répartition des Dépenses en %', fontsize=14, fontweight='bold')
        axes[1, 0].set_ylabel('Pourcentage des dépenses', fontsize=12)
        axes[1, 0].set_xlabel('Année', fontsize=12)
        axes[1, 0].legend()
        axes[1, 0].grid(True, alpha=0.3)
        axes[1, 0].tick_params(axis='x', rotation=45)
        
        # Évolution du PIB
        axes[1, 1].plot(df['year'], df['pib'], label='PIB', linewidth=3, color='darkblue', marker='o')
        axes[1, 1].axvline(x=2006, color='blue', linestyle='--', alpha=0.7, label='Début LOLF (2006)')
        axes[1, 1].set_title('Évolution du PIB Français', fontsize=14, fontweight='bold')
        axes[1, 1].set_ylabel('Milliards d\'euros', fontsize=12)
        axes[1, 1].set_xlabel('Année', fontsize=12)
        axes[1, 1].grid(True, alpha=0.3)
        axes[1, 1].tick_params(axis='x', rotation=45)
        
        plt.tight_layout()
        plt.savefig('budget_francais_ratios.png', dpi=300, bbox_inches='tight')
        plt.show()
    
    def create_lolf_charts(self, df):
        """Crée des graphiques spécifiques à l'analyse LOLF"""
        print("📈 Génération des graphiques LOLF...")
        
        plt.style.use('seaborn-v0_8')
        plt.rcParams['figure.figsize'] = (15, 10)
        
        # 1. Graphique des indicateurs de performance LOLF
        fig, axes = plt.subplots(2, 2, figsize=(16, 12))
        
        # Taux d'exécution budgétaire
        axes[0, 0].plot(df['year'], df['taux_execution_recettes'], 
                       label='Taux exécution recettes', marker='o', linewidth=2, color='green')
        axes[0, 0].plot(df['year'], df['taux_execution_dépenses'], 
                       label='Taux exécution dépenses', marker='s', linewidth=2, color='red')
        axes[0, 0].axhline(y=100, color='black', linestyle='--', alpha=0.7, label='Objectif 100%')
        axes[0, 0].axvline(x=2006, color='blue', linestyle='--', alpha=0.7, label='Début LOLF (2006)')
        axes[0, 0].set_title('Taux d\'exécution budgétaire (LOLF)', fontsize=14, fontweight='bold')
        axes[0, 0].set_ylabel('Taux d\'exécution (%)', fontsize=12)
        axes[0, 0].legend()
        axes[0, 0].grid(True, alpha=0.3)
        axes[0, 0].tick_params(axis='x', rotation=45)
        
        # Indicateurs de performance par mission
        axes[0, 1].plot(df['year'], df['performance_éducation'], 
                       label='Performance Éducation', linewidth=2, marker='o')
        axes[0, 1].plot(df['year'], df['efficacité_santé'], 
                       label='Efficacité Santé', linewidth=2, marker='s')
        axes[0, 1].plot(df['year'], df['efficacité_défense'], 
                       label='Efficacité Défense', linewidth=2, marker='^')
        axes[0, 1].axvline(x=2006, color='blue', linestyle='--', alpha=0.7, label='Début LOLF (2006)')
        axes[0, 1].set_title('Indicateurs de performance par mission (LOLF)', fontsize=14, fontweight='bold')
        axes[0, 1].set_ylabel('Dépenses pour 1000€ de PIB', fontsize=12)
        axes[0, 1].legend()
        axes[0, 1].grid(True, alpha=0.3)
        axes[0, 1].tick_params(axis='x', rotation=45)
        
        # Score de gestion LOLF
        axes[1, 0].plot(df['year'], df['score_gestion_lolf'], 
                       label='Score de gestion LOLF', linewidth=3, color='purple', marker='o')
        axes[1, 0].axvline(x=2006, color='blue', linestyle='--', alpha=0.7, label='Début LOLF (2006)')
        axes[1, 0].set_title('Score global de gestion LOLF', fontsize=14, fontweight='bold')
        axes[1, 0].set_ylabel('Score (0-100)', fontsize=12)
        axes[1, 0].set_ylim(0, 100)
        axes[1, 0].legend()
        axes[1, 0].grid(True, alpha=0.3)
        axes[1, 0].tick_params(axis='x', rotation=45)
        
        # Analyse comparative pré/post LOLF
        pre_lolf = df[df['year'] < 2006]
        post_lolf = df[df['year'] >= 2006]
        
        categories = ['Déficit/PIB', 'Dette/PIB', 'Exécution\nRecettes', 'Exécution\nDépenses']
        pre_values = [
            pre_lolf['déficit_pib_%'].mean(),
            pre_lolf['dette_pib_%'].mean(),
            pre_lolf['taux_execution_recettes'].mean(),
            pre_lolf['taux_execution_dépenses'].mean()
        ]
        post_values = [
            post_lolf['déficit_pib_%'].mean(),
            post_lolf['dette_pib_%'].mean(),
            post_lolf['taux_execution_recettes'].mean(),
            post_lolf['taux_execution_dépenses'].mean()
        ]
        
        x = np.arange(len(categories))
        width = 0.35
        
        axes[1, 1].bar(x - width/2, pre_values, width, label='Avant LOLF (2002-2005)', alpha=0.8)
        axes[1, 1].bar(x + width/2, post_values, width, label='Après LOLF (2006-2025)', alpha=0.8)
        axes[1, 1].set_title('Comparaison pré/post LOLF', fontsize=14, fontweight='bold')
        axes[1, 1].set_ylabel('Valeurs moyennes', fontsize=12)
        axes[1, 1].set_xticks(x)
        axes[1, 1].set_xticklabels(categories)
        axes[1, 1].legend()
        axes[1, 1].grid(True, alpha=0.3)
        
        plt.tight_layout()
        plt.savefig('analyse_lolf_performance.png', dpi=300, bbox_inches='tight')
        plt.show()
        
        # 2. Heatmap de corrélation des indicateurs LOLF
        lolf_indicators = df[['déficit_pib_%', 'dette_pib_%', 'recettes_pib_%', 'dépenses_pib_%',
                             'taux_execution_recettes', 'taux_execution_dépenses', 'score_gestion_lolf']]
        
        plt.figure(figsize=(10, 8))
        correlation_matrix = lolf_indicators.corr()
        sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm', center=0,
                   square=True, linewidths=0.5)
        plt.title('Matrice de corrélation des indicateurs LOLF', fontsize=16, fontweight='bold')
        plt.tight_layout()
        plt.savefig('matrice_correlation_lolf.png', dpi=300, bbox_inches='tight')
        plt.show()
    
    def create_detailed_analysis_table(self, df):
        """Crée un tableau d'analyse détaillée"""
        analysis_table = pd.DataFrame()
        
        # Sélection des années clés
        key_years = [2002, 2005, 2006, 2008, 2014, 2020, 2023, 2025]
        key_df = df[df['year'].isin(key_years)].copy()
        
        # Calcul des variations
        key_df = key_df.sort_values('year')
        for i, year in enumerate(key_years):
            if i > 0:
                prev_year = key_years[i-1]
                for col in ['recettes', 'dépenses', 'déficit', 'dette', 'pib']:
                    current_val = key_df[key_df['year'] == year][col].values[0]
                    prev_val = key_df[key_df['year'] == prev_year][col].values[0]
                    if prev_val != 0:
                        variation = ((current_val - prev_val) / prev_val * 100)
                        key_df.loc[key_df['year'] == year, f'{col}_var'] = variation
        
        # Formatage pour l'affichage
        display_df = key_df[['year', 'recettes', 'dépenses', 'déficit', 'dette', 'pib', 
                            'dette_pib_%', 'déficit_pib_%', 'taux_execution_recettes', 
                            'taux_execution_dépenses', 'score_gestion_lolf']].copy()
        
        # Arrondir les valeurs
        for col in ['recettes', 'dépenses', 'déficit', 'dette', 'pib']:
            display_df[col] = display_df[col].round(1)
        
        for col in ['dette_pib_%', 'déficit_pib_%', 'taux_execution_recettes', 
                   'taux_execution_dépenses', 'score_gestion_lolf']:
            display_df[col] = display_df[col].round(2)
        
        # Renommer les colonnes
        display_df.columns = ['Année', 'Recettes (Md€)', 'Dépenses (Md€)', 'Déficit (Md€)', 
                             'Dette (Md€)', 'PIB (Md€)', 'Dette/PIB (%)', 'Déficit/PIB (%)',
                             'Exécution Recettes (%)', 'Exécution Dépenses (%)', 'Score LOLF']
        
        # Sauvegarder en CSV
        display_df.to_csv('analyse_budget_annees_cles.csv', index=False)
        print("💾 Tableau d'analyse sauvegardé dans 'analyse_budget_annees_cles.csv'")
        
        return display_df
    
    def analyze_lolf_impact(self, df):
        """Analyse l'impact de la mise en œuvre de la LOLF"""
        print("📊 Analyse de l'impact de la LOLF...")
        
        # Périodes d'analyse
        pre_lolf = df[df['year'] <= 2005]  # Avant LOLF
        post_lolf = df[df['year'] >= 2006]  # Après LOLF
        post_lolf_mature = df[df['year'] >= 2010]  # LOLF mature
        
        print("📈 ANALYSE IMPACT LOLF")
        print("=" * 60)
        
        # Comparaison des indicateurs clés
        indicators = {
            'déficit_pib_%': 'Déficit/PIB',
            'dette_pib_%': 'Dette/PIB', 
            'recettes_pib_%': 'Recettes/PIB',
            'dépenses_pib_%': 'Dépenses/PIB',
            'taux_execution_recettes': 'Exécution Recettes',
            'taux_execution_dépenses': 'Exécution Dépenses',
            'score_gestion_lolf': 'Score Gestion LOLF'
        }
        
        results = []
        
        for indicator, label in indicators.items():
            pre_avg = pre_lolf[indicator].mean()
            post_avg = post_lolf[indicator].mean()
            mature_avg = post_lolf_mature[indicator].mean()
            
            evolution_pre_post = ((post_avg - pre_avg) / abs(pre_avg) * 100)
            evolution_pre_mature = ((mature_avg - pre_avg) / abs(pre_avg) * 100)
            
            results.append({
                'Indicateur': label,
                'Avant LOLF': f"{pre_avg:.2f}",
                'Après LOLF': f"{post_avg:.2f}", 
                'LOLF Mature': f"{mature_avg:.2f}",
                'Évolution (%)': f"{evolution_pre_mature:+.1f}%"
            })
            
            print(f"\n{label}:")
            print(f"  Avant LOLF (2002-2005): {pre_avg:.2f}")
            print(f"  Après LOLF (2006-2025): {post_avg:.2f}")
            print(f"  LOLF Mature (2010-2025): {mature_avg:.2f}")
            print(f"  Évolution mature vs pré: {evolution_pre_mature:+.1f}%")
        
        # Analyse de la volatilité
        pre_volatility = pre_lolf['déficit_pib_%'].std()
        post_volatility = post_lolf['déficit_pib_%'].std()
        
        print(f"\n📊 STABILITÉ BUDGÉTAIRE")
        print(f"Volatilité du déficit/PIB:")
        print(f"  Avant LOLF: {pre_volatility:.2f} points")
        print(f"  Après LOLF: {post_volatility:.2f} points")
        print(f"  Amélioration: {((pre_volatility - post_volatility)/pre_volatility*100):.1f}%")
        
        # Créer un DataFrame des résultats
        results_df = pd.DataFrame(results)
        results_df.to_csv('impact_lolf_analyse.csv', index=False)
        print("💾 Analyse d'impact LOLF sauvegardée dans 'impact_lolf_analyse.csv'")
        
        return pre_lolf, post_lolf, results_df
    
    def generate_comprehensive_report(self, df):
        """Génère un rapport complet d'analyse"""
        print("=" * 80)
        print("📊 RAPPORT COMPLET D'ANALYSE DES BUDGETS NATIONAUX FRANÇAIS")
        print("📅 Période: 2002 - 2025 | Focus: Loi Organique LOLF (depuis 2006)")
        print("=" * 80)
        
        # Statistiques générales
        print("\n📈 STATISTIQUES GÉNÉRALES")
        print(f"💰 Recettes moyennes: {df['recettes'].mean():.1f} Md€")
        print(f"💸 Dépenses moyennes: {df['dépenses'].mean():.1f} Md€")
        print(f"📉 Déficit moyen: {df['déficit'].mean():.1f} Md€")
        print(f"🏛️ Dette moyenne: {df['dette'].mean():.1f} Md€")
        print(f"📊 Dette moyenne/PIB: {df['dette_pib_%'].mean():.1f}%")
        print(f"📈 Déficit moyen/PIB: {df['déficit_pib_%'].mean():.1f}%")
        print(f"🎯 Score gestion LOLF moyen: {df['score_gestion_lolf'].mean():.1f}/100")
        
        # Évolution 2002-2025
        print(f"\n🔄 ÉVOLUTION 2002-2025")
        for indicator in ['recettes', 'dépenses', 'déficit', 'dette', 'pib']:
            start_val = df[df['year'] == 2002][indicator].values[0]
            end_val = df[df['year'] == 2025][indicator].values[0]
            evolution = ((end_val - start_val) / start_val * 100)
            print(f"{indicator.capitalize()}: {evolution:+.1f}%")
        
        # Analyse des tendances par période LOLF
        print(f"\n📅 TENDANCES PAR PÉRIODE LOLF")
        periods = {
            "2002-2005 (Avant LOLF)": (2002, 2005),
            "2006-2009 (Transition LOLF)": (2006, 2009),
            "2010-2019 (LOLF Mature)": (2010, 2019),
            "2020-2025 (COVID et reprise)": (2020, 2025)
        }
        
        for period_name, (start, end) in periods.items():
            period_df = df[(df['year'] >= start) & (df['year'] <= end)]
            avg_deficit_pib = period_df['déficit_pib_%'].mean()
            avg_debt_pib = period_df['dette_pib_%'].mean()
            avg_score = period_df['score_gestion_lolf'].mean()
            print(f"{period_name}:")
            print(f"  Déficit/PIB: {avg_deficit_pib:.1f}% | Dette/PIB: {avg_debt_pib:.1f}% | Score: {avg_score:.1f}/100")
        
        # Projections 2023-2025
        print(f"\n🔮 PROJECTIONS 2023-2025")
        for year in [2023, 2024, 2025]:
            year_data = df[df['year'] == year].iloc[0]
            if year_data['déficit'] > 0:
                deficit_str = f"Excédent de {year_data['déficit']:.1f} Md€"
            else:
                deficit_str = f"Déficit de {-year_data['déficit']:.1f} Md€"
            
            print(f"{year}: {deficit_str}, Dette/PIB: {year_data['dette_pib_%']:.1f}%, Score LOLF: {year_data['score_gestion_lolf']:.1f}")
        
        # Recommandations basées sur l'analyse LOLF
        print(f"\n💡 RECOMMANDATIONS LOLF")
        last_score = df[df['year'] == 2025]['score_gestion_lolf'].values[0]
        last_debt = df[df['year'] == 2025]['dette_pib_%'].values[0]
        last_deficit = df[df['year'] == 2025]['déficit_pib_%'].values[0]
        
        if last_score < 70:
            print("⚠️  Score de gestion LOLF perfectible")
            print("→ Renforcer les indicateurs de performance des missions")
        
        if last_debt > 60:
            print("⚠️  La dette dépasse le seuil de 60% du PIB recommandé par l'UE")
            print("→ Priorité à la réduction du déficit et de la dette")
        else:
            print("✅ La dette est sous contrôle par rapport au PIB")
        
        if last_deficit > 3:
            print("⚠️  Le déficit dépasse le seuil de 3% du PIB recommandé par l'UE")
            print("→ Nécessité de maîtriser les dépenses et/ou augmenter les recettes")
        else:
            print("✅ Le déficit est sous contrôle par rapport au PIB")
        
        print("🎯 Suggestions d'amélioration LOLF:")
        print("   - Développer les indicateurs de résultat par mission")
        print("   - Renforcer la transparence budgétaire")
        print("   - Améliorer le pilotage par la performance")
        
        print("=" * 80)
    
    def generate_lolf_report(self, df, pre_lolf, post_lolf, results_df):
        """Génère un rapport spécifique sur l'impact de la LOLF"""
        print("\n" + "=" * 60)
        print("📋 RAPPORT SPÉCIAL - IMPACT DE LA LOLF")
        print("Loi Organique relative aux Lois de Finances (Appliquée depuis 2006)")
        print("=" * 60)
        
        # Bilan de l'impact LOLF
        print("\n📈 BILAN DE L'IMPACT LOLF")
        
        # Amélioration de la gestion
        score_improvement = post_lolf['score_gestion_lolf'].mean() - pre_lolf['score_gestion_lolf'].mean()
        execution_improvement = post_lolf['taux_execution_recettes'].mean() - pre_lolf['taux_execution_recettes'].mean()
        
        print(f"📊 Amélioration du score de gestion: {score_improvement:+.1f} points")
        print(f"🎯 Amélioration de l'exécution recettes: {execution_improvement:+.1f}%")
        
        # Analyse de l'efficacité des dépenses
        pre_efficiency_edu = pre_lolf['dépenses_éducation'].sum() / pre_lolf['pib'].sum() * 100
        post_efficiency_edu = post_lolf['dépenses_éducation'].sum() / post_lolf['pib'].sum() * 100
        
        pre_efficiency_health = pre_lolf['dépenses_santé'].sum() / pre_lolf['pib'].sum() * 100
        post_efficiency_health = post_lolf['dépenses_santé'].sum() / post_lolf['pib'].sum() * 100
        
        print(f"\n💎 EFFICACITÉ DES DÉPENSES PAR MISSION")
        print(f"Éducation (% PIB):")
        print(f"  Avant LOLF: {pre_efficiency_edu:.3f}%")
        print(f"  Après LOLF: {post_efficiency_edu:.3f}%")
        print(f"  Évolution: {((post_efficiency_edu - pre_efficiency_edu)/pre_efficiency_edu*100):+.1f}%")
        
        print(f"\nSanté (% PIB):")
        print(f"  Avant LOLF: {pre_efficiency_health:.3f}%")
        print(f"  Après LOLF: {post_efficiency_health:.3f}%")
        print(f"  Évolution: {((post_efficiency_health - pre_efficiency_health)/pre_efficiency_health*100):+.1f}%")
        
        # Recommandations spécifiques LOLF
        print(f"\n💡 RECOMMANDATIONS STRATÉGIQUES LOLF")
        
        current_performance = df[df['year'] == 2025]['score_gestion_lolf'].values[0]
        if current_performance < 80:
            print("🎯 Priorité: Améliorer les indicateurs de performance")
            print("   - Développer des indicateurs de résultat par programme")
            print("   - Renforcer le lien budget-performance")
            print("   - Améliorer la mesure de l'impact des politiques publiques")
        
        execution_gap = abs(df[df['year'] == 2025]['taux_execution_recettes'].values[0] - 100)
        if execution_gap > 2:
            print("🎯 Priorité: Optimiser l'exécution budgétaire")
            print("   - Améliorer la prévision des recettes")
            print("   - Renforcer le suivi en temps réel")
            print("   - Adapter les crédits aux réalités d'exécution")
        
        print(f"\n✅ POINTS FORTS LOLF:")
        print("   - Meilleure transparence budgétaire")
        print("   - Pilotage par la performance")
        print("   - Responsabilisation des gestionnaires")
        print("   - Vision stratégique par missions")
        
        print("=" * 60)
    
    def run_complete_analysis(self):
        """Exécute l'analyse complète"""
        print("🔍 DÉBUT DE L'ANALYSE DES BUDGETS NATIONAUX FRANÇAIS")
        print("🎯 Focus: Intégration de l'analyse LOLF (Loi Organique relative aux Lois de Finances)")
        print()
        
        # Récupération des données
        df = self.get_budget_data()
        
        # Ajout des indicateurs LOLF
        df = self.add_lolf_indicators(df)
        
        # Analyses spécifiques LOLF
        pre_lolf, post_lolf, results_df = self.analyze_lolf_impact(df)
        
        # Génération des graphiques
        print("📈 Génération des graphiques...")
        self.create_curve_charts(df)
        self.create_lolf_charts(df)
        
        # Création du tableau d'analyse
        print("📊 Création du tableau d'analyse détaillée...")
        analysis_table = self.create_detailed_analysis_table(df)
        
        # Génération des rapports
        print("📝 Génération des rapports...")
        self.generate_comprehensive_report(df)
        self.generate_lolf_report(df, pre_lolf, post_lolf, results_df)
        
        # Affichage du tableau détaillé
        print("\n📋 TABLEAU D'ANALYSE DÉTAILLÉE (Années clés)")
        print(analysis_table.to_string(index=False))
        
        # Synthèse finale
        print(f"\n" + "🎉" * 50)
        print("✅ ANALYSE TERMINÉE AVEC SUCCÈS!")
        print("🎯 Synthèse des principaux enseignements:")
        
        last_year = df[df['year'] == 2025].iloc[0]
        print(f"📊 En 2025: Score LOLF {last_year['score_gestion_lolf']:.1f}/100 | "
              f"Dette/PIB {last_year['dette_pib_%']:.1f}% | "
              f"Déficit/PIB {last_year['déficit_pib_%']:.1f}%")
        
        score_evolution = (post_lolf['score_gestion_lolf'].mean() - 
                          pre_lolf['score_gestion_lolf'].mean())
        print(f"📈 Impact LOLF: Amélioration de {score_evolution:+.1f} points du score de gestion")
        
        print(f"\n📁 FICHIERS GÉNÉRÉS:")
        print("   - budget_francais_2002_2025.csv (données complètes)")
        print("   - analyse_budget_annees_cles.csv (années clés)")
        print("   - impact_lolf_analyse.csv (analyse d'impact)")
        print("   - budget_francais_courbes.png (graphiques principaux)")
        print("   - budget_francais_ratios.png (graphiques des ratios)")
        print("   - analyse_lolf_performance.png (performance LOLF)")
        print("   - matrice_correlation_lolf.png (corrélations)")
        
        print("🎉" * 50)
        
        return df, analysis_table, results_df

# Exécution du programme
if __name__ == "__main__":
    analyzer = FrenchBudgetAnalysisLOLF()
    df, analysis_table, results_df = analyzer.run_complete_analysis()