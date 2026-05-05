#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Gestion de la Base de Données SQLite
Pour l'application de Gestion de Vente et Stock
"""

import sqlite3
from datetime import datetime, date
import os

class Database:
    def __init__(self, db_name='gestion_stock.db'):
        self.db_name = db_name
        self.conn = None
        self.cursor = None
    
    def connecter(self):
        """Se connecte à la base de données"""
        try:
            self.conn = sqlite3.connect(self.db_name)
            self.cursor = self.conn.cursor()
            print(f"✅ Connecté à la base de données: {self.db_name}")
        except sqlite3.Error as e:
            print(f"❌ Erreur de connexion: {e}")
    
    def initialiser(self):
        """Crée les tables si elles n'existent pas"""
        self.connecter()
        
        # Table des produits
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS produits (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nom TEXT NOT NULL UNIQUE,
                prix REAL NOT NULL,
                stock INTEGER NOT NULL,
                date_creation TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Table des ventes
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS ventes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                produit_id INTEGER NOT NULL,
                quantite INTEGER NOT NULL,
                prix_total REAL NOT NULL,
                date_vente TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (produit_id) REFERENCES produits(id)
            )
        ''')
        
        # Table des mouvements de stock
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS mouvements_stock (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                produit_id INTEGER NOT NULL,
                quantite_avant INTEGER NOT NULL,
                quantite_apres INTEGER NOT NULL,
                type_mouvement TEXT NOT NULL,
                date_mouvement TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (produit_id) REFERENCES produits(id)
            )
        ''')
        
        self.conn.commit()
        print("✅ Tables créées/vérifiées avec succès")
    
    def ajouter_produit(self, nom, prix, stock):
        """Ajoute un nouveau produit"""
        try:
            self.cursor.execute('''
                INSERT INTO produits (nom, prix, stock)
                VALUES (?, ?, ?)
            ''', (nom, prix, stock))
            self.conn.commit()
            print(f"✅ Produit '{nom}' ajouté avec succès")
            return True
        except sqlite3.IntegrityError:
            print(f"❌ Le produit '{nom}' existe déjà")
            return False
        except sqlite3.Error as e:
            print(f"❌ Erreur: {e}")
            return False
    
    def obtenir_tous_produits(self):
        """Retourne tous les produits"""
        try:
            self.cursor.execute('SELECT id, nom, prix, stock FROM produits')
            return self.cursor.fetchall()
        except sqlite3.Error as e:
            print(f"❌ Erreur: {e}")
            return []
    
    def obtenir_produit_par_id(self, produit_id):
        """Retourne un produit par son ID"""
        try:
            self.cursor.execute('SELECT * FROM produits WHERE id = ?', (produit_id,))
            return self.cursor.fetchone()
        except sqlite3.Error as e:
            print(f"❌ Erreur: {e}")
            return None
    
    def modifier_produit(self, produit_id, nom=None, prix=None, stock=None):
        """Modifie les informations d'un produit"""
        try:
            if nom:
                self.cursor.execute('UPDATE produits SET nom = ? WHERE id = ?', (nom, produit_id))
            if prix is not None:
                self.cursor.execute('UPDATE produits SET prix = ? WHERE id = ?', (prix, produit_id))
            if stock is not None:
                self.cursor.execute('UPDATE produits SET stock = ? WHERE id = ?', (stock, produit_id))
            
            self.conn.commit()
            print(f"✅ Produit ID {produit_id} modifié")
            return True
        except sqlite3.Error as e:
            print(f"❌ Erreur: {e}")
            return False
    
    def supprimer_produit(self, produit_id):
        """Supprime un produit"""
        try:
            self.cursor.execute('DELETE FROM produits WHERE id = ?', (produit_id,))
            self.conn.commit()
            print(f"✅ Produit ID {produit_id} supprimé")
            return True
        except sqlite3.Error as e:
            print(f"❌ Erreur: {e}")
            return False
    
    def enregistrer_vente(self, produit_id, quantite):
        """Enregistre une vente et met à jour le stock"""
        try:
            # Vérifier le stock
            produit = self.obtenir_produit_par_id(produit_id)
            if not produit or produit[3] < quantite:
                print("❌ Stock insuffisant")
                return False
            
            # Calculer le prix total
            prix_total = produit[2] * quantite
            
            # Enregistrer la vente
            self.cursor.execute('''
                INSERT INTO ventes (produit_id, quantite, prix_total)
                VALUES (?, ?, ?)
            ''', (produit_id, quantite, prix_total))
            
            # Mettre à jour le stock
            nouveau_stock = produit[3] - quantite
            self.cursor.execute('''
                UPDATE produits SET stock = ? WHERE id = ?
            ''', (nouveau_stock, produit_id))
            
            # Enregistrer le mouvement
            self.cursor.execute('''
                INSERT INTO mouvements_stock (produit_id, quantite_avant, quantite_apres, type_mouvement)
                VALUES (?, ?, ?, ?)
            ''', (produit_id, produit[3], nouveau_stock, 'VENTE'))
            
            self.conn.commit()
            print(f"✅ Vente enregistrée: {quantite}x Produit ID {produit_id}")
            return True
        except sqlite3.Error as e:
            print(f"❌ Erreur: {e}")
            return False
    
    def obtenir_toutes_ventes(self):
        """Retourne toutes les ventes"""
        try:
            self.cursor.execute('''
                SELECT id, produit_id, quantite, prix_total, date_vente FROM ventes ORDER BY date_vente DESC
            ''')
            return self.cursor.fetchall()
        except sqlite3.Error as e:
            print(f"❌ Erreur: {e}")
            return []
    
    def obtenir_ventes_jour(self, jour):
        """Retourne les ventes d'un jour spécifique"""
        try:
            self.cursor.execute('''
                SELECT * FROM ventes WHERE DATE(date_vente) = ?
            ''', (jour,))
            return self.cursor.fetchall()
        except sqlite3.Error as e:
            print(f"❌ Erreur: {e}")
            return []
    
    def obtenir_mouvements_stock(self, produit_id=None):
        """Retourne les mouvements de stock"""
        try:
            if produit_id:
                self.cursor.execute('''
                    SELECT * FROM mouvements_stock WHERE produit_id = ? ORDER BY date_mouvement DESC
                ''', (produit_id,))
            else:
                self.cursor.execute('''
                    SELECT * FROM mouvements_stock ORDER BY date_mouvement DESC
                ''')
            return self.cursor.fetchall()
        except sqlite3.Error as e:
            print(f"❌ Erreur: {e}")
            return []
    
    def fermer(self):
        """Ferme la connexion à la base de données"""
        if self.conn:
            self.conn.close()
            print("✅ Base de données fermée")

if __name__ == '__main__':
    # Test de la base de données
    db = Database()
    db.initialiser()
    
    # Ajouter quelques produits de test
    db.ajouter_produit('Laptop', 999.99, 5)
    db.ajouter_produit('Souris', 29.99, 50)
    db.ajouter_produit('Clavier', 79.99, 20)
    
    # Afficher les produits
    print("\nProduits:")
    for p in db.obtenir_tous_produits():
        print(f"  {p}")
    
    db.fermer()
