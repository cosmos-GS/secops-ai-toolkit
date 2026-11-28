import json
import glob

def auditer_politique(chemin_fichier):
    print(f"\n🔍 Audit du fichier : {chemin_fichier}")
    with open(chemin_fichier, "r", encoding="utf-8") as f:
        data = json.load(f)

    failles = 0
    for regle in data.get("Statement", []):
        effet = regle.get("Effect")
        principal = regle.get("Principal")
        actions = regle.get("Action", [])
        if isinstance(actions, str):
            actions = [actions]

        # Règle 1 : Vérifier si le bucket est ouvert au monde entier ("*")
        if effet == "Allow" and principal == "*":
            print("   🚨 [CRITIQUE] Exposition publique détectée (Principal: '*') ! Risque de fuite massive.")
            failles += 1

        # Règle 2 : Vérifier les droits administrateurs excessifs ("s3:*")
        if effet == "Allow" and ("*" in actions or "s3:*" in actions):
            print("   ⚠️ [MAJEUR] Violation du moindre privilège (Action wildcard '*' autorisée).")
            failles += 1

        # Règle 3 : Vérifier l'absence de restriction réseau (Condition IP)
        if effet == "Allow" and "Condition" not in regle:
            print("   ⚠️ [MOYEN] Aucune restriction d'adresse IP (Condition manquante).")
            failles += 1

    if failles == 0:
        print("   ✅ CONFORME : Politique sécurisée et conforme aux normes d'entreprise.")

print("==================================================================")
print("☁️ SCANNER DE CONFORMITÉ CLOUD (CSPM / IAM AUDITOR)")
print("==================================================================")

for fichier in sorted(glob.glob("/home/admin-lab/labs_cloud/*.json")):
    auditer_politique(fichier)

print("\n==================================================================")
