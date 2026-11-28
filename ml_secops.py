import pandas as pd
from sklearn.ensemble import IsolationForest

# 1. Chargement des données de télémétrie
df = pd.read_json("/home/admin-lab/labs_reseau/historique_secops.jsonl", lines=True)
df['horodatage'] = pd.to_datetime(df['horodatage'])

# 2. Feature Engineering : Extraire l'heure du jour pour éliminer les faux positifs matinaux
df['heure'] = df['horodatage'].dt.hour

# Sélection des variables explicatives (Features)
features = ['heure', 'cpu_pourcent', 'ram_pourcent', 'paquets_bloques']
X = df[features]

# 3. Initialisation et entraînement du modèle Isolation Forest
# contamination=0.05 indique au modèle qu'environ 5% du trafic sur 7 jours est anormal
modele = IsolationForest(n_estimators=100, contamination=0.05, random_state=42)
df['prediction'] = modele.fit_predict(X)
df['score_anomalie'] = modele.decision_function(X)

# 4. Filtrage des anomalies détectées par l'IA (prediction == -1)
anomalies = df[df['prediction'] == -1].sort_values(by='score_anomalie')

print("==================================================================")
print("🤖 RAPPORT DE DÉTECTION PAR MACHINE LEARNING (ISOLATION FOREST)")
print("==================================================================")
print(f"Total des relevés analysés : {len(df)} heures")
print(f"Anomalies isolées par l'IA : {len(anomalies)} événements critiques\n")

for _, row in anomalies.iterrows():
    # Diagnostic automatique de la cause
    cause = "Attaque Réseau / CPU" if row['paquets_bloques'] > 50 else "Saturation Mémoire (Fuite RAM)"
    print(f"🚨 [{row['horodatage']}] Score IA: {row['score_anomalie']:+.3f} | {cause:<30} | Paquets: {row['paquets_bloques']:<3} | CPU: {row['cpu_pourcent']}% | RAM: {row['ram_pourcent']}%")

# 5. Exportation des prédictions pour tableau de bord
df.to_csv("/home/admin-lab/labs_reseau/predictions_ml_secops.csv", index=False, sep=";", decimal=",")
print("\n💾 Prédictions exportées : predictions_ml_secops.csv")
print("==================================================================")
