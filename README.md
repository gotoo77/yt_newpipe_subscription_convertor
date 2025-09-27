# Convertisseur CSV → JSON pour NewPipe

🌐 **[Utiliser l'outil en ligne](https://gotoo77.github.io/yt_newpipe_subscription_convertor/)** 🌐

Ce projet permet de convertir les fichiers CSV d'abonnements YouTube (exportés via Google Takeout) en format JSON compatible avec NewPipe.

## 📋 Description

NewPipe est une application Android open-source qui permet de regarder YouTube sans publicités. Ce convertisseur facilite l'importation de vos abonnements YouTube existants dans NewPipe en convertissant le fichier CSV de Google Takeout au format JSON requis par NewPipe.

## 📥 Comment obtenir votre fichier CSV d'abonnements

1. Allez sur [Google Takeout](https://takeout.google.com/)
2. Décochez tout, puis sélectionnez uniquement "YouTube et YouTube Music"
3. Cliquez sur "Données multiples" → Décochez tout sauf "abonnements"
4. Continuez et créez l'archive
5. Téléchargez l'archive et extrayez le fichier CSV des abonnements

Le fichier CSV aura cette structure :
```csv
ID des chaînes,URL des chaînes,Titres des chaînes
UC-2JUs_G21BrJ0efehwGkUw,http://www.youtube.com/channel/UC-2JUs_G21BrJ0efehwGkUw,Scary Pockets
UC0WP5P-ufpRfjbNrmOWwLBQ,http://www.youtube.com/channel/UC0WP5P-ufpRfjbNrmOWwLBQ,The Weeknd
```

## 🚀 Méthodes de conversion

### Méthode 1 : Interface Web (Recommandée) 🌐

**Avantages :** Aucune installation requise, interface simple et intuitive

**Étapes :**
1. Ouvrez le fichier `conv.html` dans votre navigateur web
2. Cliquez sur "Sélectionner un fichier" et choisissez votre fichier CSV d'abonnements
3. Cliquez sur "Convertir en JSON"
4. Le résultat JSON s'affiche à l'écran
5. Cliquez sur "Télécharger le fichier JSON" pour sauvegarder le fichier

**Fonctionnalités de l'interface web :**
- Traitement direct dans le navigateur (aucune donnée envoyée sur internet)
- Aperçu du JSON généré
- Téléchargement automatique du fichier de sortie
- Gestion des caractères spéciaux et accents

### Méthode 2 : Script Python 🐍

**Avantages :** Automatisation possible, traitement par lots, personnalisation facile

**Prérequis :**
- Python 3.x installé sur votre système
- Modules `csv` et `json` (inclus par défaut avec Python)

**Étapes :**
1. Placez votre fichier CSV dans le même dossier que `conv.py`
2. Renommez votre fichier CSV en `subscriptions.csv` (ou modifiez le nom dans le script)
3. Ouvrez un terminal dans le dossier du projet
4. Exécutez la commande :
   ```bash
   python conv.py
   ```
   ou sur certains systèmes :
   ```bash
   python3 conv.py
   ```
5. Le fichier `subscriptions.json` sera créé dans le même dossier

**Code du script Python :**
```python
import csv
import json

# Lire le fichier CSV
with open('subscriptions.csv', mode='r', encoding='utf-8') as csv_file:
    csv_reader = csv.DictReader(csv_file)
    subscriptions = []
    for row in csv_reader:
        subscriptions.append({
            "service_id": 0,
            "url": row["URL des chaînes"].replace("http://", "https://"),
            "name": row["Titres des chaînes"]
        })

# Créer le JSON final
output = {
    "app_version": "0.28.0",
    "app_version_int": 1005,
    "subscriptions": subscriptions
}

# Écrire le fichier JSON
with open('subscriptions.json', mode='w', encoding='utf-8') as json_file:
    json.dump(output, json_file, ensure_ascii=False, indent=2)
```

**Personnalisation du script :**
- Changez le nom du fichier d'entrée en modifiant `'subscriptions.csv'`
- Changez le nom du fichier de sortie en modifiant `'subscriptions.json'`
- Modifiez la version de l'app en changeant `"app_version"` et `"app_version_int"`

## 📱 Importer dans NewPipe

Une fois le fichier JSON créé :

1. **Transférer le fichier sur Android :**
   - Via câble USB : copiez `subscriptions.json` dans le dossier de téléchargement
   - Via cloud : uploadez sur Google Drive/Dropbox puis téléchargez sur le téléphone
   - Via email : envoyez-vous le fichier par email

2. **Importer dans NewPipe :**
   - Ouvrez NewPipe sur votre appareil Android
   - Allez dans les Paramètres (icône ⚙️)
   - Sélectionnez "Contenu" puis "Importer/Exporter"
   - Choisissez "Importer depuis un fichier"
   - Naviguez et sélectionnez le fichier `subscriptions.json`
   - Confirmez l'importation

## 📁 Structure du projet

```
yt_newpipe_subscription_convertor/
├── README.md              # Ce guide
├── conv.py               # Script Python de conversion
├── conv.html             # Interface web de conversion
└── subscriptions.csv     # Fichier CSV d'exemple
```

## 🔧 Format des données

### Entrée (CSV)
```csv
ID des chaînes,URL des chaînes,Titres des chaînes
UC-2JUs_G21BrJ0efehwGkUw,http://www.youtube.com/channel/UC-2JUs_G21BrJ0efehwGkUw,Scary Pockets
```

### Sortie (JSON)
```json
{
  "app_version": "0.28.0",
  "app_version_int": 1005,
  "subscriptions": [
    {
      "service_id": 0,
      "url": "https://www.youtube.com/channel/UC-2JUs_G21BrJ0efehwGkUw",
      "name": "Scary Pockets"
    }
  ]
}
```

## ✨ Fonctionnalités

- ✅ Conversion automatique HTTP → HTTPS
- ✅ Deux interfaces : web et ligne de commande
- ✅ Gestion complète de l'UTF-8 (caractères spéciaux et accents)
- ✅ Format JSON compatible NewPipe v0.28.0+
- ✅ Traitement local (pas d'envoi de données sur internet)

## 🐛 Résolution de problèmes

### Erreur avec le script Python
```bash
# Si "python" ne fonctionne pas, essayez :
python3 conv.py

# Vérifiez la version de Python :
python --version
```

### Le fichier CSV n'est pas reconnu
- Vérifiez que les colonnes sont bien nommées : "ID des chaînes", "URL des chaînes", "Titres des chaînes"
- Assurez-vous que l'encodage est UTF-8
- Vérifiez qu'il n'y a pas de lignes vides en début de fichier

### NewPipe ne reconnaît pas le JSON
- Vérifiez que NewPipe est à jour (v0.28.0 minimum)
- Assurez-vous que le fichier JSON n'est pas corrompu
- Vérifiez que toutes les URLs sont valides

### Caractères bizarres dans les noms
- Problème d'encodage : assurez-vous que votre fichier CSV est en UTF-8
- Ouvrez le CSV dans un éditeur de texte qui supporte UTF-8

## 🛠️ Développement

Pour modifier le code :

**Python :** Éditez `conv.py` avec votre éditeur préféré
**Interface web :** Éditez `conv.html` - le JavaScript est intégré dans le fichier

## 📄 Licence

Projet libre d'utilisation et de modification.

---

**💡 Conseil :** Utilisez l'interface web pour des conversions occasionnelles, et le script Python si vous devez traiter régulièrement des fichiers ou automatiser le processus.
