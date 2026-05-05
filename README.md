# 📊 Gestion de Vente et Stock

Application complète de gestion de vente et stock avec interface graphique en Python.

## ✨ Fonctionnalités

- ✅ **Gestion des Produits**
  - Ajouter des produits
  - Modifier les prix et stocks
  - Supprimer des produits
  - Voir la liste complète

- ✅ **Gestion des Ventes**
  - Enregistrer les ventes
  - Mise à jour automatique du stock
  - Calcul automatique du prix total

- ✅ **Historique & Statistiques**
  - Voir toutes les ventes
  - Statistiques en temps réel
  - Historique des mouvements de stock

- ✅ **Base de Données**
  - SQLite local
  - Données persistantes
  - Sauvegardes automatiques

## 🚀 Installation

### Prérequis
- Python 3.7 ou plus récent
- pip (gestionnaire de paquets Python)

### Étapes d'installation

1. **Cloner le repository**
```bash
git clone https://github.com/fammouchas-dotcom/gestion-vente-stock.git
cd gestion-vente-stock
```

2. **Installer les dépendances**
```bash
pip install -r requirements.txt
```

3. **Lancer l'application**
```bash
python main.py
```

## 💻 Utilisation

### 🏠 Onglet Accueil
- Affiche les statistiques rapides
- Nombre de produits
- Stock total
- Ventes du jour

### 📦 Onglet Produits
- Remplissez les champs (Nom, Prix, Stock)
- Cliquez "Ajouter Produit"
- Modifiez ou supprimez les produits existants
- Rafraîchissez la liste avec "Rafraîchir Liste"

### 🛒 Onglet Ventes
- Sélectionnez un produit dans la liste
- Entrez la quantité
- Cliquez "Enregistrer Vente"
- Le stock se met à jour automatiquement

### 📈 Onglet Historique
- Consultez toutes les ventes
- Exportez en CSV (fonctionnalité bonus)
- Voir les statistiques détaillées

## 📦 Compiler en EXE (Windows)

### Installation de PyInstaller
```bash
pip install PyInstaller
```

### Compiler
```bash
python build_exe.py
```

### Résultat
Le fichier EXE sera créé dans le dossier `dist/`:
```
dist/GestionVenteStock.exe
```

### Utilisation du EXE
- Double-cliquez sur `GestionVenteStock.exe`
- Gardez le fichier `gestion_stock.db` dans le même dossier
- Vous pouvez créer un raccourci sur le bureau

## 📂 Structure du Projet

```
gestion-vente-stock/
├── main.py                  # Application principale (Interface GUI)
├── database.py              # Gestion de la base de données
├── build_exe.py             # Script de compilation en EXE
├── requirements.txt         # Dépendances Python
├── README.md                # Ce fichier
├── .gitignore               # Fichiers à ignorer par Git
└── gestion_stock.db         # Base de données (créée automatiquement)
```

## 🛠️ Améliorations Futures

- [ ] Authentification des utilisateurs
- [ ] Rapports PDF
- [ ] Export Excel
- [ ] Gestion des fournisseurs
- [ ] Codes-barres
- [ ] Synchronisation cloud
- [ ] Mode déconnecté
- [ ] Sauvegarde automatique

## 🐛 Dépannage

### "ModuleNotFoundError: No module named 'PySimpleGUI'"
```bash
pip install PySimpleGUI
```

### "ModuleNotFoundError: No module named 'sqlite3'"
SQLite3 est inclus avec Python. Réinstallez Python si ce message apparaît.

### Le EXE ne se lance pas
- Vérifiez que `gestion_stock.db` est dans le même dossier
- Certains antivirus peuvent bloquer le fichier (autorisez-le)
- Essayez en tant qu'administrateur

## 📝 Licence

Projet Open Source - Libre d'utilisation

## 👤 Auteur

- **GitHub**: [fammouchas-dotcom](https://github.com/fammouchas-dotcom)

## 📞 Support

Pour toute question ou problème:
1. Vérifiez le dossier "Dépannage" ci-dessus
2. Créez une issue GitHub
3. Contactez l'auteur

---

**Bon usage de l'application! 🎉**
