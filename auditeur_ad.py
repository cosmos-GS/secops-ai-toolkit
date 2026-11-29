import json
from collections import Counter

# Simulation de journaux d'événements Windows Security (Domain Controller GEMBLOUX.LOCAL)
# Event ID 4625 = Échec de connexion (Logon Failure)
# Event ID 4769 = Demande de ticket de service Kerberos (TGS Request)
# Event ID 4728 = Ajout d'un utilisateur dans un groupe privilégié (Domain Admins)

logs_windows_dc = [
    {"event_id": 4625, "user": "lucas.martin", "ip": "192.168.10.45", "details": "Bad password"},
    {"event_id": 4625, "user": "chloe.dupont", "ip": "192.168.10.45", "details": "Bad password"},
    {"event_id": 4625, "user": "karim.benali", "ip": "192.168.10.45", "details": "Bad password"},
    {"event_id": 4625, "user": "elena.rossi", "ip": "192.168.10.45", "details": "Bad password"},
    {"event_id": 4625, "user": "marc.lefevre", "ip": "192.168.10.45", "details": "Bad password"},
    {"event_id": 4769, "user": "lucas.martin", "ip": "192.168.10.45", "service": "MSSQLSvc/db01.gembloux.local", "encryption": "0x17 (RC4)"},
    {"event_id": 4769, "user": "lucas.martin", "ip": "192.168.10.45", "service": "HTTP/intranet.gembloux.local", "encryption": "0x17 (RC4)"},
    {"event_id": 4769, "user": "lucas.martin", "ip": "192.168.10.45", "service": "CIFS/backup.gembloux.local", "encryption": "0x17 (RC4)"},
    {"event_id": 4728, "user": "lucas.martin", "target_group": "Domain Admins", "actor": "svc_backup"}
]

def analyser_evenements_ad(logs):
    print("==================================================================")
    print("🏢 AUDIT DE SÉCURITÉ ACTIVE DIRECTORY (DOMAINE : GEMBLOUX.LOCAL)")
    print("==================================================================")

    # 1. Détection de Password Spraying (Plusieurs comptes distincts échouent depuis une même IP)
    echecs_par_ip = {}
    for log in logs:
        if log["event_id"] == 4625:
            echecs_par_ip.setdefault(log["ip"], set()).add(log["user"])

    for ip, comptes in echecs_par_ip.items():
        if len(comptes) >= 4:
            print(f"\n🚨 [ALERTE CRITIQUE] Attaque par PASSWORD SPRAYING détectée !")
            print(f"   - Source IP       : {ip}")
            print(f"   - Comptes ciblés  : {len(comptes)} utilisateurs ({', '.join(comptes)})")

    # 2. Détection de Kerberoasting (Demandes de tickets TGS chiffrés en faible RC4 '0x17')
    requetes_rc4 = [l for l in logs if l["event_id"] == 4769 and "RC4" in l.get("encryption", "")]
    if len(requetes_rc4) >= 2:
        attaquant = requetes_rc4[0]["user"]
        services = [r["service"] for r in requetes_rc4]
        print(f"\n🚨 [ALERTE CRITIQUE] Tentative de KERBEROASTING détectée !")
        print(f"   - Compte compromis : {attaquant} (IP: {requetes_rc4[0]['ip']})")
        print(f"   - Tickets extraits : {', '.join(services)}")
        print(f"   - Remédiation      : Désactiver le chiffrement RC4 dans les GPO et imposer AES-256.")

    # 3. Détection d'Élévation de Privilèges (Ajout au groupe Domain Admins)
    for log in logs:
        if log["event_id"] == 4728 and log["target_group"] == "Domain Admins":
            print(f"\n🔥 [INCIDENT MAJEUR] Élévation de privilèges : '{log['user']}' ajouté à 'Domain Admins' par '{log['actor']}' !")

    print("\n==================================================================")

if __name__ == "__main__":
    analyser_evenements_ad(logs_windows_dc)
