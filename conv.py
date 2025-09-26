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
