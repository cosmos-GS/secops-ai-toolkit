# SecOps & AI Toolkit — Détection d'Intrusion, Cloud & Automatisation

Dépôt regroupant une suite d'outils en **Python**, **YAML** et **HCL (Terraform)** combinant Data Science et Cybersécurité opérationnelle (SecOps) pour superviser et protéger des infrastructures hybrides.

## Modules inclus (1 à 7)

1. **Détection de DNS Tunneling (`detecteur_dns.py`)** : Capture passive (`Scapy`) et calcul de l'entropie de Shannon pour repérer l'exfiltration de données en sous-domaines.
2. **Sonde de Télémétrie (`sonde_secops.py`)** : Collecte de santé matérielle et de l'état des services critiques (`psutil`) avec export JSON/JSON Lines.
3. **Détection d'Anomalies IA (`ml_secops.py`)** : Feature engineering (`Pandas`) et modèle non supervisé `Isolation Forest` (Scikit-Learn) pour isoler les attaques ou fuites mémoire.
4. **Audit Active Directory (`auditeur_ad.py`)** : Corrélation d'événements Windows (Password Spraying, Kerberoasting, élévation Domain Admins).
5. **Auditeur Cloud / CSPM (`auditeur_cloud.py`)** : Analyse statique des politiques IAM JSON pour valider le principe du moindre privilège.
6. **Kubernetes Durci (`app_securisee.yaml`)** : Manifeste haute disponibilité (non-root, pas d'élévation de privilèges, système de fichiers en lecture seule).
7. **Infrastructure as Code (`main.tf`)** : Déploiement Terraform d'un bucket S3 avec blocage strict des accès publics.

## Utilisation rapide

```bash
sudo apt update && sudo apt install -y python3-scapy python3-psutil python3-pandas python3-sklearn
python3 ml_secops.py
python3 auditeur_ad.py
python3 auditeur_cloud.py
```

*L'intégralité du code et de la documentation détaillée est disponible directement dans le fichier `README.md` du dépôt.*
