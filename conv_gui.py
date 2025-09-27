#!/usr/bin/env python3
"""
Convertisseur NewPipe - Interface Graphique
Convertit les fichiers CSV d'export YouTube en format JSON NewPipe
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext
import csv
import json
import os
import threading
from datetime import datetime

class NewPipeConverter:
    def __init__(self, root):
        self.root = root
        self.root.title("Convertisseur NewPipe - CSV vers JSON")
        self.root.geometry("600x500")
        self.root.resizable(True, True)
        
        # Variables
        self.input_file = tk.StringVar()
        self.output_file = tk.StringVar()
        
        self.setup_ui()
        
    def setup_ui(self):
        # Style
        style = ttk.Style()
        style.theme_use('clam')
        
        # Frame principal
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configuration du redimensionnement
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        
        # Titre
        title_label = ttk.Label(main_frame, text="🔄 Convertisseur NewPipe", 
                               font=('Arial', 16, 'bold'))
        title_label.grid(row=0, column=0, columnspan=3, pady=(0, 20))
        
        # Section fichier d'entrée
        ttk.Label(main_frame, text="📁 Fichier CSV d'entrée:", 
                 font=('Arial', 10, 'bold')).grid(row=1, column=0, sticky=tk.W, pady=5)
        
        entry_frame = ttk.Frame(main_frame)
        entry_frame.grid(row=2, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 10))
        entry_frame.columnconfigure(0, weight=1)
        
        self.input_entry = ttk.Entry(entry_frame, textvariable=self.input_file, width=50)
        self.input_entry.grid(row=0, column=0, sticky=(tk.W, tk.E), padx=(0, 5))
        
        ttk.Button(entry_frame, text="Parcourir...", 
                  command=self.browse_input_file).grid(row=0, column=1)
        
        # Section fichier de sortie
        ttk.Label(main_frame, text="💾 Fichier JSON de sortie:", 
                 font=('Arial', 10, 'bold')).grid(row=3, column=0, sticky=tk.W, pady=(10, 5))
        
        output_frame = ttk.Frame(main_frame)
        output_frame.grid(row=4, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 10))
        output_frame.columnconfigure(0, weight=1)
        
        self.output_entry = ttk.Entry(output_frame, textvariable=self.output_file, width=50)
        self.output_entry.grid(row=0, column=0, sticky=(tk.W, tk.E), padx=(0, 5))
        
        ttk.Button(output_frame, text="Parcourir...", 
                  command=self.browse_output_file).grid(row=0, column=1)
        
        # Boutons d'action
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=5, column=0, columnspan=3, pady=20)
        
        self.convert_btn = ttk.Button(button_frame, text="🚀 Convertir", 
                                     command=self.convert_file, style='Accent.TButton')
        self.convert_btn.pack(side=tk.LEFT, padx=5)
        
        ttk.Button(button_frame, text="🗑️ Effacer", 
                  command=self.clear_fields).pack(side=tk.LEFT, padx=5)
        
        ttk.Button(button_frame, text="❓ Aide", 
                  command=self.show_help).pack(side=tk.LEFT, padx=5)
        
        # Barre de progression
        self.progress = ttk.Progressbar(main_frame, mode='indeterminate')
        self.progress.grid(row=6, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 10))
        
        # Zone de log
        ttk.Label(main_frame, text="📝 Journal de conversion:", 
                 font=('Arial', 10, 'bold')).grid(row=7, column=0, sticky=tk.W, pady=(10, 5))
        
        self.log_text = scrolledtext.ScrolledText(main_frame, height=12, width=70)
        self.log_text.grid(row=8, column=0, columnspan=3, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 10))
        main_frame.rowconfigure(8, weight=1)
        
        # Bouton pour effacer les logs
        ttk.Button(main_frame, text="🧹 Effacer les logs", 
                  command=self.clear_logs).grid(row=9, column=0, sticky=tk.W)
        
        # Informations de statut
        self.status_label = ttk.Label(main_frame, text="Prêt à convertir", 
                                     foreground="green")
        self.status_label.grid(row=9, column=2, sticky=tk.E)
        
    def log(self, message):
        """Ajoute un message au journal avec timestamp"""
        timestamp = datetime.now().strftime("%H:%M:%S")
        self.log_text.insert(tk.END, f"[{timestamp}] {message}\n")
        self.log_text.see(tk.END)
        self.root.update_idletasks()
        
    def browse_input_file(self):
        """Ouvre le dialogue pour sélectionner le fichier CSV d'entrée"""
        filename = filedialog.askopenfilename(
            title="Sélectionner le fichier CSV d'abonnements YouTube",
            filetypes=[("Fichiers CSV", "*.csv"), ("Tous les fichiers", "*.*")]
        )
        if filename:
            self.input_file.set(filename)
            # Auto-générer le nom du fichier de sortie
            base_name = os.path.splitext(filename)[0]
            self.output_file.set(f"{base_name}_newpipe.json")
            self.log(f"📂 Fichier sélectionné: {os.path.basename(filename)}")
            
    def browse_output_file(self):
        """Ouvre le dialogue pour sélectionner le fichier JSON de sortie"""
        filename = filedialog.asksaveasfilename(
            title="Sauvegarder le fichier JSON NewPipe",
            defaultextension=".json",
            filetypes=[("Fichiers JSON", "*.json"), ("Tous les fichiers", "*.*")]
        )
        if filename:
            self.output_file.set(filename)
            self.log(f"💾 Fichier de sortie: {os.path.basename(filename)}")
            
    def clear_fields(self):
        """Efface tous les champs"""
        self.input_file.set("")
        self.output_file.set("")
        self.log("🗑️ Champs effacés")
        
    def clear_logs(self):
        """Efface la zone de logs"""
        self.log_text.delete(1.0, tk.END)
        
    def show_help(self):
        """Affiche l'aide"""
        help_text = """
🔄 Convertisseur NewPipe - Aide

Ce programme convertit les fichiers CSV d'export YouTube en format JSON compatible avec NewPipe.

📝 Instructions:
1. Exportez vos abonnements YouTube depuis Google Takeout
2. Sélectionnez le fichier CSV avec le bouton "Parcourir..."
3. Choisissez où sauvegarder le fichier JSON (optionnel)
4. Cliquez sur "Convertir"

📋 Format CSV requis:
- Colonne "URL des chaînes"
- Colonne "Titres des chaînes"

💡 Le fichier JSON généré peut être importé directement dans NewPipe via:
Paramètres → Contenu → Importer/Exporter → Importer depuis un fichier
        """
        messagebox.showinfo("Aide - Convertisseur NewPipe", help_text)
        
    def convert_file(self):
        """Lance la conversion dans un thread séparé"""
        if not self.input_file.get():
            messagebox.showerror("Erreur", "Veuillez sélectionner un fichier CSV d'entrée")
            return
            
        if not self.output_file.get():
            messagebox.showerror("Erreur", "Veuillez spécifier un fichier de sortie")
            return
            
        # Désactiver le bouton pendant la conversion
        self.convert_btn.config(state='disabled')
        self.progress.start()
        self.status_label.config(text="Conversion en cours...", foreground="orange")
        
        # Lancer la conversion dans un thread
        thread = threading.Thread(target=self.do_conversion)
        thread.daemon = True
        thread.start()
        
    def do_conversion(self):
        """Effectue la conversion réelle"""
        try:
            input_path = self.input_file.get()
            output_path = self.output_file.get()
            
            self.log(f"🔄 Début de la conversion...")
            self.log(f"📂 Fichier source: {os.path.basename(input_path)}")
            
            # Vérifier que le fichier d'entrée existe
            if not os.path.exists(input_path):
                raise FileNotFoundError(f"Le fichier '{input_path}' n'existe pas")
                
            # Lire le fichier CSV
            subscriptions = []
            with open(input_path, mode='r', encoding='utf-8') as csv_file:
                csv_reader = csv.DictReader(csv_file)
                row_count = 0
                
                for row in csv_reader:
                    subscriptions.append({
                        "service_id": 0,
                        "url": row["URL des chaînes"].replace("http://", "https://"),
                        "name": row["Titres des chaînes"]
                    })
                    row_count += 1
                    
                    # Log de progression tous les 10 éléments
                    if row_count % 10 == 0:
                        self.log(f"📊 {row_count} abonnements traités...")
            
            self.log(f"📈 {row_count} abonnements trouvés dans le CSV")
            
            # Créer le JSON final
            output = {
                "app_version": "0.28.0",
                "app_version_int": 1005,
                "subscriptions": subscriptions
            }
            
            # Écrire le fichier JSON
            with open(output_path, mode='w', encoding='utf-8') as json_file:
                json.dump(output, json_file, ensure_ascii=False, indent=2)
            
            file_size = os.path.getsize(output_path)
            
            self.log(f"✅ Conversion réussie !")
            self.log(f"📄 Fichier créé: {os.path.basename(output_path)}")
            self.log(f"📊 {len(subscriptions)} abonnements convertis")
            self.log(f"💾 Taille du fichier: {file_size} bytes")
            
            # Mettre à jour l'interface dans le thread principal
            self.root.after(0, self.conversion_success)
            
        except KeyError as e:
            error_msg = f"Colonne manquante dans le CSV: {e}"
            self.log(f"❌ Erreur: {error_msg}")
            self.log("💡 Vérifiez que le CSV contient 'URL des chaînes' et 'Titres des chaînes'")
            self.root.after(0, lambda: self.conversion_error(error_msg))
            
        except Exception as e:
            error_msg = f"Erreur lors de la conversion: {str(e)}"
            self.log(f"❌ {error_msg}")
            self.root.after(0, lambda: self.conversion_error(error_msg))
            
    def conversion_success(self):
        """Appelé quand la conversion réussit"""
        self.progress.stop()
        self.convert_btn.config(state='normal')
        self.status_label.config(text="Conversion terminée avec succès !", foreground="green")
        messagebox.showinfo("Succès", "Conversion terminée avec succès !\n\nLe fichier JSON est prêt à être importé dans NewPipe.")
        
    def conversion_error(self, error_msg):
        """Appelé quand la conversion échoue"""
        self.progress.stop()
        self.convert_btn.config(state='normal')
        self.status_label.config(text="Erreur lors de la conversion", foreground="red")
        messagebox.showerror("Erreur de conversion", error_msg)

def main():
    root = tk.Tk()
    app = NewPipeConverter(root)
    root.mainloop()

if __name__ == "__main__":
    main()