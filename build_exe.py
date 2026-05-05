#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script pour compiler l'application en fichier EXE avec PyInstaller
"""

import os
import sys
import subprocess

def build_exe():
    """Crée l'exécutable EXE"""
    print("\n" + "="*60)
    print("🔨 COMPILATION EN FICHIER EXE")
    print("="*60)
    
    try:
        # Commande PyInstaller
        cmd = [
            'pyinstaller',
            '--onefile',  # Fichier unique
            '--windowed',  # Sans console
            '--icon=icon.ico',  # Icône (optionnel)
            '--name=GestionVenteStock',  # Nom de l'application
            '--add-data=gestion_stock.db:.',  # Inclure la base de données
            'main.py'
        ]
        
        print("\n📦 Commande en cours...")
        print(f"Commande: {' '.join(cmd)}\n")
        
        # Exécuter PyInstaller
        result = subprocess.run(cmd, capture_output=True, text=True)
        
        if result.returncode == 0:
            print("\n" + "="*60)
            print("✅ COMPILATION RÉUSSIE!")
            print("="*60)
            print("\n📁 Fichier créé:")
            print(f"   dist/GestionVenteStock.exe")
            print("\n💡 Vous pouvez maintenant:")
            print("   1. Partager le fichier EXE à d'autres utilisateurs")
            print("   2. Créer un raccourci sur le bureau")
            print("   3. L'ajouter au menu Démarrer")
            print("\n⚠️  Remarques:")
            print("   - Gardez la base de données 'gestion_stock.db' au même endroit")
            print("   - Certains antivirus peuvent signaler l'EXE (c'est normal)")
            print("="*60 + "\n")
        else:
            print("\n❌ ERREUR lors de la compilation:")
            print(result.stderr)
            sys.exit(1)
    
    except FileNotFoundError:
        print("\n❌ PyInstaller n'est pas installé!")
        print("\n📦 Pour installer, exécutez:")
        print("   pip install PyInstaller")
        print("\nEnsuite, relancez ce script.\n")
        sys.exit(1)
    
    except Exception as e:
        print(f"\n❌ Erreur: {e}\n")
        sys.exit(1)

if __name__ == '__main__':
    build_exe()
