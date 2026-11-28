import json
import subprocess
from datetime import datetime
import psutil

def verifier_materiel():
    return {
        "cpu_pourcent": psutil.cpu_percent(interval=1),
        "ram_pourcent": psutil.virtual_memory().percent,
        "disque_racine_pourcent": psutil.disk_usage('/').percent
    }

def verifier_services(liste_services):
    etats = {}
    for service in liste_services:
        res = subprocess.run(["systemctl", "is-active", service], capture_output=True, text=True)
        statut = res.stdout.strip()
        etats[service] = "ACTIF" if statut == "active" else f"ALERTE ({statut})"
    return etats

def compter_alertes_parefeu():
    res = subprocess.run(
        "sudo journalctl -k --since '24 hours ago' | grep -c 'UFW BLOCK'",
        shell=True, capture_output=True, text=True
    )
    try:
        return int(res.stdout.strip())
    except ValueError:
        return 0

def generer_rapport():
    print("==========================================================")
    print("🔍 EXÉCUTION DE LA SONDE D'AUDIT SECOPS EN COURS...")
    print("==========================================================")

    services_a_surveiller = ["ssh", "ufw", "apache2", "docker", "wg-quick@wg0"]
    
    rapport = {
        "horodatage": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "serveur": "ubuntu-server-lab",
        "sante_materielle": verifier_materiel(),
        "etat_services": verifier_services(services_a_surveiller),
        "securite_reseau": {
            "paquets_bloques_24h": compter_alertes_parefeu()
        }
    }

    print(f"\n📊 SANTÉ MATÉRIELLE :")
    print(f"   - CPU utilisé    : {rapport['sante_materielle']['cpu_pourcent']} %")
    print(f"   - RAM utilisée   : {rapport['sante_materielle']['ram_pourcent']} %")
    print(f"   - Disque utilisé : {rapport['sante_materielle']['disque_racine_pourcent']} %")

    print(f"\n🛡️ ÉTAT DES SERVICES CRITIQUES :")
    for srv, etat in rapport['etat_services'].items():
        icone = "✅" if etat == "ACTIF" else "🚨"
        print(f"   {icone} {srv:<15} : {etat}")

    print(f"\n🔥 SÉCURITÉ PÉRIMÉTRIQUE :")
    print(f"   - Paquets bloqués (24h) : {rapport['securite_reseau']['paquets_bloques_24h']}")

    fichier_sortie = "/home/admin-lab/labs_reseau/rapport_audit.json"
    with open(fichier_sortie, "w", encoding="utf-8") as f:
        json.dump(rapport, f, indent=4, ensure_ascii=False)
    
    print(f"\n💾 Rapport structuré exporté : {fichier_sortie}")
    print("==========================================================")

if __name__ == "__main__":
    generer_rapport()
