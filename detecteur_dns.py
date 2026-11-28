import math
from scapy.all import sniff, DNS, DNSQR

def calculer_entropie(texte):
    if not texte:
        return 0
    frequences = {}
    for caractere in texte:
        frequences[caractere] = frequences.get(caractere, 0) + 1
    entropie = 0
    longueur = len(texte)
    for count in frequences.values():
        p = count / longueur
        entropie -= p * math.log2(p)
    return entropie

def analyser_paquet(paquet):
    # Si le paquet contient une requête DNS
    if paquet.haslayer(DNS) and paquet.getlayer(DNS).qr == 0:
        try:
            # Extraction du nom de domaine (ex: google.com.)
            domaine = paquet[DNSQR].qname.decode('utf-8').strip('.')
            score = calculer_entropie(domaine)
            
            if score > 3.5:
                print(f"🚨 [ALERT SOC] DNS Tunneling détecté ! Domaine: {domaine:<30} | Entropie: {score:.2f}")
            else:
                print(f"[✅ DNS] Requête légitime : {domaine:<30} | Entropie: {score:.2f}")
        except Exception:
            pass

print("==========================================================")
print("🚀 CAPTEUR IPS ACTIVE : Surveillance du port 53 (DNS)...")
print("==========================================================")

# Lancement de la capture en tâche de fond sur le port DNS (UDP 53)
sniff(filter="udp port 53", prn=analyser_paquet, store=0)
