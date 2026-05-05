#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Application de Gestion de Vente et Stock
Interface Graphique avec PySimpleGUI
"""

import PySimpleGUI as sg
import database
from datetime import datetime
import os

# Configuration du thème
sg.theme('DarkBlue3')
sg.set_options(font=('Arial', 10))

class GestionVenteStock:
    def __init__(self):
        self.db = database.Database()
        self.db.initialiser()
        
    def creer_interface(self):
        """Crée l'interface graphique principale"""
        
        # Onglet Accueil
        tab_accueil = [
            [sg.Text('📊 GESTION DE VENTE ET STOCK', font=('Arial', 16, 'bold'))],
            [sg.Text('')],
            [sg.Text('Bienvenue dans votre application de gestion !', font=('Arial', 12))],
            [sg.Text('')],
            [sg.Frame('Statistiques Rapides', [
                [sg.Text(f'Total Produits: ', font=('Arial', 11)), sg.Text(key='stat_produits', font=('Arial', 11, 'bold'), text_color='lightgreen')],
                [sg.Text(f'Stock Total: ', font=('Arial', 11)), sg.Text(key='stat_stock', font=('Arial', 11, 'bold'), text_color='lightblue')],
                [sg.Text(f'Ventes Aujourd\'hui: ', font=('Arial', 11)), sg.Text(key='stat_ventes', font=('Arial', 11, 'bold'), text_color='lightyellow')],
            ])],
            [sg.Text('')],
            [sg.Button('Rafraîchir', size=(12, 1)), sg.Button('Quitter', size=(12, 1))]
        ]
        
        # Onglet Produits
        tab_produits = [
            [sg.Text('📦 GESTION DES PRODUITS', font=('Arial', 14, 'bold'))],
            [sg.Text('')],
            [sg.Text('Nom:', size=(10, 1)), sg.InputText(key='prod_nom', size=(20, 1))],
            [sg.Text('Prix:', size=(10, 1)), sg.InputText(key='prod_prix', size=(20, 1))],
            [sg.Text('Stock:', size=(10, 1)), sg.InputText(key='prod_stock', size=(20, 1))],
            [sg.Text('')],
            [sg.Button('Ajouter Produit', size=(15, 1)), sg.Button('Modifier', size=(15, 1)), sg.Button('Supprimer', size=(15, 1))],
            [sg.Text('')],
            [sg.Text('Liste des Produits:', font=('Arial', 11, 'bold'))],
            [sg.Listbox(values=[], size=(50, 12), key='liste_produits', select_mode=sg.LISTBOX_SELECT_MODE_SINGLE)],
            [sg.Button('Rafraîchir Liste', size=(15, 1))]
        ]
        
        # Onglet Ventes
        tab_ventes = [
            [sg.Text('🛒 ENREGISTRER UNE VENTE', font=('Arial', 14, 'bold'))],
            [sg.Text('')],
            [sg.Text('Sélectionner Produit:', size=(15, 1))],
            [sg.Listbox(values=[], size=(40, 8), key='liste_produits_vente', select_mode=sg.LISTBOX_SELECT_MODE_SINGLE)],
            [sg.Text('')],
            [sg.Text('Quantité:', size=(15, 1)), sg.InputText(key='quantite_vente', size=(10, 1))],
            [sg.Text('')],
            [sg.Button('Enregistrer Vente', size=(18, 1), button_color=('white', 'green'))],
            [sg.Text('')],
            [sg.Multiline(size=(50, 8), key='vente_output', disabled=True)]
        ]
        
        # Onglet Historique
        tab_historique = [
            [sg.Text('📈 HISTORIQUE DES VENTES', font=('Arial', 14, 'bold'))],
            [sg.Text('')],
            [sg.Button('Charger Historique', size=(18, 1)), sg.Button('Exporter en CSV', size=(18, 1))],
            [sg.Text('')],
            [sg.Multiline(size=(60, 15), key='historique_output', disabled=True)]
        ]
        
        # Disposition des onglets
        layout = [
            [sg.TabGroup([
                [sg.Tab('🏠 Accueil', tab_accueil)],
                [sg.Tab('📦 Produits', tab_produits)],
                [sg.Tab('🛒 Ventes', tab_ventes)],
                [sg.Tab('📈 Historique', tab_historique)]
            ], key='TABGROUP')],
        ]
        
        return sg.Window('Gestion de Vente et Stock', layout, finalize=True, size=(700, 650))
    
    def charger_statistiques(self, window):
        """Charge les statistiques sur l'onglet accueil"""
        produits = self.db.obtenir_tous_produits()
        stock_total = sum(p[3] for p in produits) if produits else 0
        ventes_hoje = len(self.db.obtenir_ventes_jour(datetime.now().date()))
        
        window['stat_produits'].update(str(len(produits) if produits else 0))
        window['stat_stock'].update(str(stock_total))
        window['stat_ventes'].update(str(ventes_hoje))
    
    def charger_produits(self, window):
        """Charge la liste des produits"""
        produits = self.db.obtenir_tous_produits()
        liste = [f"ID:{p[0]} | {p[1]} | Prix: {p[2]}€ | Stock: {p[3]}" for p in produits] if produits else ["Aucun produit"]
        window['liste_produits'].update(liste)
        window['liste_produits_vente'].update(liste)
    
    def ajouter_produit(self, window, values):
        """Ajoute un nouveau produit"""
        try:
            nom = values['prod_nom'].strip()
            prix = float(values['prod_prix'])
            stock = int(values['prod_stock'])
            
            if not nom or prix < 0 or stock < 0:
                sg.popup_error('Erreur', 'Veuillez remplir correctement les champs')
                return
            
            self.db.ajouter_produit(nom, prix, stock)
            sg.popup_ok('Succès', f'Produit "{nom}" ajouté avec succès!')
            
            # Réinitialiser les champs
            window['prod_nom'].update('')
            window['prod_prix'].update('')
            window['prod_stock'].update('')
            
            self.charger_produits(window)
        except ValueError:
            sg.popup_error('Erreur', 'Prix et Stock doivent être des nombres')
    
    def enregistrer_vente(self, window, values):
        """Enregistre une vente"""
        try:
            if not values['liste_produits_vente']:
                sg.popup_error('Erreur', 'Sélectionnez un produit')
                return
            
            selection = values['liste_produits_vente'][0]
            produit_id = int(selection.split('|')[0].split(':')[1])
            quantite = int(values['quantite_vente'])
            
            if quantite <= 0:
                sg.popup_error('Erreur', 'La quantité doit être positive')
                return
            
            resultat = self.db.enregistrer_vente(produit_id, quantite)
            
            if resultat:
                output = f"✅ Vente enregistrée avec succès!\nProduit ID: {produit_id}\nQuantité: {quantite}\nDate: {datetime.now()}\n"
                window['vente_output'].update(output)
                window['quantite_vente'].update('')
                self.charger_produits(window)
                self.charger_statistiques(window)
            else:
                sg.popup_error('Erreur', 'Stock insuffisant ou produit introuvable')
        except ValueError:
            sg.popup_error('Erreur', 'Quantité doit être un nombre')
    
    def charger_historique(self, window):
        """Charge l'historique des ventes"""
        ventes = self.db.obtenir_toutes_ventes()
        if not ventes:
            window['historique_output'].update('Aucune vente enregistrée')
            return
        
        output = "ID | Produit ID | Quantité | Prix Total | Date\n"
        output += "=" * 60 + "\n"
        for v in ventes:
            output += f"{v[0]} | {v[1]} | {v[2]} | {v[3]}€ | {v[4]}\n"
        
        window['historique_output'].update(output)
    
    def run(self):
        """Lance l'application"""
        window = self.creer_interface()
        self.charger_produits(window)
        self.charger_statistiques(window)
        
        while True:
            event, values = window.read()
            
            if event == sg.WINDOW_CLOSED or event == 'Quitter':
                break
            
            elif event == 'Rafraîchir':
                self.charger_statistiques(window)
                self.charger_produits(window)
            
            elif event == 'Rafraîchir Liste':
                self.charger_produits(window)
            
            elif event == 'Ajouter Produit':
                self.ajouter_produit(window, values)
            
            elif event == 'Enregistrer Vente':
                self.enregistrer_vente(window, values)
            
            elif event == 'Charger Historique':
                self.charger_historique(window)
        
        window.close()

if __name__ == '__main__':
    app = GestionVenteStock()
    app.run()
