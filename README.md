
# SecOps & AI Toolkit — Détection d'Intrusion et Audit Automatisé

![Python](https://shields.io)
![Linux](https://shields.io)
![Security](https://shields.io)
![License](https://shields.io)

## Présentation du Projet

Ce dépôt regroupe une suite d'outils développés en **Python** alliant **Data Science** et **Cybersécurité opérationnelle (SecOps)**. L'objectif est de dépasser les limites des règles de sécurité statiques traditionnelles en utilisant l'analyse statistique, l'apprentissage automatique non supervisé (*Machine Learning*) et l'automatisation pour superviser, auditer et protéger une infrastructure Linux et Cloud.

---

## Architecture et Modules

Le projet est structuré autour de 4 briques complémentaires couvrant le cycle de vie de la sécurité :

### 1. Détection de DNS Tunneling en Temps Réel (`detecteur_dns.py`)
* **Problématique :** Les pare-feu autorisent le trafic DNS (UDP/53), ce qui permet aux logiciels malveillants d'exfiltrer des données discrètement dans les sous-domaines.
* **Approche technique :** Capture passive des paquets réseau via `Scapy` et calcul à la volée de l'**entropie de Shannon** sur les noms de domaine interrogés.
* **Résultat :** Identification immédiate des chaînes de caractères à fort désordre aléatoire (données chiffrées ou encodées) tout en préservant la fluidité du trafic.

### 2. Sonde d'Observabilité & Télémétrie Système (`sonde_secops.py`)
* **Problématique :** Nécessité de centraliser la santé matérielle, l'état des services critiques (`ssh`, `ufw`, `apache2`, `docker`, `wg-quick@wg0`) et les alertes pare-feu.
* **Approche technique :** Collecte non intrusive via `psutil` et `subprocess`, et exportation au format structuré **JSON / JSON Lines** pour alimenter des pipelines analytiques.

### 3. Détection d'Anomalies Comportementales par IA (`ml_secops.py`)
* **Problématique :** Les seuils fixes génèrent de nombreux faux positifs lors des pics d'activité légitimes (cycles jour/nuit).
* **Approche technique :** 
  * *Feature Engineering* temporel avec **Pandas** (extraction de l'heure du jour).
  * Entraînement d'un modèle non supervisé **Isolation Forest** (`Scikit-Learn`) sur les métriques multidimensionnelles (CPU, RAM, paquets bloqués, heure).
* **Résultat :** Isolation précise des attaques par force brute/scan et des fuites mémoire (*Memory Leaks*) progressives, avec exportation au format CSV compatible **PowerBI**.

### 4. Auditeur de Conformité Cloud / CSPM (`auditeur_cloud.py`)
* **Problématique :** Les erreurs de configuration des espaces de stockage (ex. Buckets S3 publics) représentent la principale cause de fuite de données dans le Cloud.
* **Approche technique :** Analyse statique automatisée des politiques IAM au format **JSON** pour vérifier l'application du principe du moindre privilège (absence de `Principal: "*"`, contrôle des wildcards `s3:*` et vérification des restrictions d'adresses IP).

---

## Installation et Prérequis

### Environnement recommandé
* **OS :** Linux (Ubuntu Server 24.04 / 26.04)
* **Python :** 3.10 ou supérieur

### Installation des dépendances
```bash
sudo apt update
sudo apt install -y python3-scapy python3-psutil python3-pandas python3-sklearn
```

---

## Exemples d'Utilisation

### Lancer le capteur réseau DNS (nécessite les privilèges root pour l'écoute interface)
```bash
sudo python3 detecteur_dns.py
```

### Exécuter l'analyse d'anomalies par Machine Learning
```bash
python3 ml_secops.py
```
*Génère automatiquement le rapport d'alertes explicables dans le terminal ainsi que le fichier `predictions_ml_secops.csv`.*

### Auditer des politiques de sécurité Cloud (IAM JSON)
```bash
python3 auditeur_cloud.py
```

---

## Bonnes Pratiques de Sécurité Appliquées

* **Moindre Privilège :** Aucun secret ou mot de passe n'est stocké en clair dans le code source.
* **Observabilité Passive :** Les outils d'écoute réseau (`store=0`) et système sont conçus pour ne pas impacter les performances de production.
* **Explicabilité (XAI) :** Les scores mathématiques générés par le modèle *Isolation Forest* sont systématiquement traduits en diagnostics métier exploitables par un analyste SOC.

---

## Avertissement Législatif

Les outils de capture réseau présents dans ce dépôt ont été développés exclusivement à des fins éducatives, d'audit interne et de défense des systèmes d'information. Ne les utilisez que sur des infrastructures dont vous êtes propriétaire ou pour lesquelles vous disposez d'une autorisation écrite explicite.

---

## Auteur

**Data Scientist & Ingénieur SecOps**  
*Spécialisé en sécurité des infrastructures Linux, Cloud Governance et IA appliquée à la cybersécurité.*

