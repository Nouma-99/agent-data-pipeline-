import pandas as pd
import re

df = pd.read_csv("clients_data.csv")

rapport = []

# 1. Doublons sur les champs métier (pas l'id)
avant = len(df)
df = df.drop_duplicates(subset=["nom", "prenom", "email", "telephone"])
rapport.append(f"Doublons supprimés : {avant - len(df)}")

# 2. Lignes avec nom manquant (critique)
mask = df["nom"].isna() | (df["nom"].astype(str).str.strip() == "")
rapport.append(f"Lignes sans nom supprimées : {mask.sum()}")
df = df[~mask]

# 3. Email invalide
def email_valide(e):
    if pd.isna(e): return False
    return bool(re.match(r"^[\w\.-]+@[\w\.-]+\.[a-z]{2,}$", str(e)))

mask = ~df["email"].apply(email_valide)
rapport.append(f"Emails invalides/manquants supprimés : {mask.sum()}")
df = df[~mask]

# 4. Téléphone invalide (10 chiffres commençant par 0)
def tel_valide(t):
    if pd.isna(t): return False
    return bool(re.match(r"^0[0-9]{9}$", str(t).strip()))

mask = ~df["telephone"].apply(tel_valide)
rapport.append(f"Téléphones invalides/manquants supprimés : {mask.sum()}")
df = df[~mask]

# 5. Date de naissance invalide ou future
df["date_naissance"] = pd.to_datetime(df["date_naissance"], errors="coerce")
mask = df["date_naissance"].isna() | (df["date_naissance"] > pd.Timestamp("today"))
rapport.append(f"Dates de naissance invalides/futures supprimées : {mask.sum()}")
df = df[~mask]

# 6. Âge incohérent
mask = (df["age"] <= 0) | (df["age"] > 100)
rapport.append(f"Âges incohérents supprimés : {mask.sum()}")
df = df[~mask]

# 7. Code postal invalide (5 chiffres, entre 01000 et 98999)
def cp_valide(cp):
    s = str(cp).strip()
    if not re.match(r"^\d{5}$", s): return False
    return 1000 <= int(s) <= 98999

mask = ~df["code_postal"].apply(cp_valide)
rapport.append(f"Codes postaux invalides supprimés : {mask.sum()}")
df = df[~mask]

# 8. Salaire aberrant (négatif ou > 500 000)
mask = (df["salaire"] < 0) | (df["salaire"] > 500000)
rapport.append(f"Salaires aberrants supprimés : {mask.sum()}")
df = df[~mask]

# 9. Réindexation
df = df.reset_index(drop=True)
df["id"] = df.index + 1

# Export
df["date_naissance"] = df["date_naissance"].dt.strftime("%Y-%m-%d")
df.to_csv("clients_nettoye.csv", index=False)

print(f"\n=== Rapport nettoyage ===")
for r in rapport: print(f"  - {r}")
print(f"\nRésultat : {len(df)} lignes conservées sur 30")
