import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import json

df = pd.read_csv("clients_nettoye.csv")
df["salaire"] = pd.to_numeric(df["salaire"], errors="coerce")

# KPIs
total_clients = len(df)
salaire_moyen = df["salaire"].mean()
age_moyen = df["age"].mean()
nb_villes = df["ville"].nunique()

# --- Chart 1 : Répartition par ville ---
ville_counts = df["ville"].value_counts().reset_index()
ville_counts.columns = ["ville", "count"]

fig_ville = go.Figure(go.Bar(
    x=ville_counts["ville"],
    y=ville_counts["count"],
    marker_color="#118DFF",
    text=ville_counts["count"],
    textposition="outside",
))
fig_ville.update_layout(
    title="Clients par ville",
    xaxis_title=None,
    yaxis_title="Nombre de clients",
    plot_bgcolor="white",
    paper_bgcolor="white",
    font=dict(family="Segoe UI", size=13),
    margin=dict(t=40, b=10, l=10, r=10),
    yaxis=dict(gridcolor="#f0f0f0"),
)

# --- Chart 2 : Tranches de salaire ---
bins = [0, 30000, 40000, 50000, 60000, 70000, float("inf")]
labels = ["< 30k", "30-40k", "40-50k", "50-60k", "60-70k", "70k+"]
df["tranche"] = pd.cut(df["salaire"].dropna(), bins=bins, labels=labels)
tranche_counts = df["tranche"].value_counts().reindex(labels).fillna(0).astype(int)

fig_salaire = go.Figure(go.Bar(
    x=tranche_counts.index.tolist(),
    y=tranche_counts.values.tolist(),
    marker_color="#E66C37",
    text=tranche_counts.values.tolist(),
    textposition="outside",
))
fig_salaire.update_layout(
    title="Tranches de salaire",
    xaxis_title=None,
    yaxis_title="Nombre de clients",
    plot_bgcolor="white",
    paper_bgcolor="white",
    font=dict(family="Segoe UI", size=13),
    margin=dict(t=40, b=10, l=10, r=10),
    yaxis=dict(gridcolor="#f0f0f0"),
)

# --- Chart 3 : Pyramide des âges ---
age_bins = [0, 20, 30, 40, 50, 60, 100]
age_labels = ["< 20", "20-29", "30-39", "40-49", "50-59", "60+"]
df["tranche_age"] = pd.cut(df["age"], bins=age_bins, labels=age_labels, right=False)
age_counts = df["tranche_age"].value_counts().reindex(age_labels).fillna(0).astype(int)

fig_age = go.Figure(go.Bar(
    x=age_counts.values.tolist(),
    y=age_counts.index.tolist(),
    orientation="h",
    marker_color="#12239E",
    text=age_counts.values.tolist(),
    textposition="outside",
))
fig_age.update_layout(
    title="Pyramide des âges",
    xaxis_title="Nombre de clients",
    yaxis_title=None,
    plot_bgcolor="white",
    paper_bgcolor="white",
    font=dict(family="Segoe UI", size=13),
    margin=dict(t=40, b=10, l=10, r=10),
    xaxis=dict(gridcolor="#f0f0f0"),
)

# Convertir les figures en JSON
def fig_to_json(fig):
    return fig.to_json()

ville_json = fig_to_json(fig_ville)
salaire_json = fig_to_json(fig_salaire)
age_json = fig_to_json(fig_age)

html = f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="UTF-8">
<title>Dashboard Clients</title>
<script src="https://cdn.plot.ly/plotly-2.32.0.min.js"></script>
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{ font-family: "Segoe UI", sans-serif; background: #f3f4f6; color: #252423; }}
  header {{
    background: #118DFF;
    color: white;
    padding: 18px 32px;
    display: flex;
    align-items: center;
    gap: 12px;
  }}
  header h1 {{ font-size: 22px; font-weight: 600; }}
  header span {{ font-size: 13px; opacity: 0.85; margin-left: auto; }}

  .kpi-bar {{
    display: flex;
    gap: 16px;
    padding: 20px 32px 0;
  }}
  .kpi {{
    background: white;
    border-radius: 8px;
    padding: 16px 24px;
    flex: 1;
    box-shadow: 0 1px 4px rgba(0,0,0,.08);
    border-top: 4px solid #118DFF;
  }}
  .kpi.orange {{ border-color: #E66C37; }}
  .kpi.dark   {{ border-color: #12239E; }}
  .kpi.green  {{ border-color: #00B050; }}
  .kpi-label {{ font-size: 12px; color: #888; text-transform: uppercase; letter-spacing: .5px; }}
  .kpi-value {{ font-size: 28px; font-weight: 700; margin-top: 4px; }}

  .charts {{
    display: grid;
    grid-template-columns: 1fr 1fr;
    grid-template-rows: auto auto;
    gap: 16px;
    padding: 20px 32px 32px;
  }}
  .card {{
    background: white;
    border-radius: 8px;
    padding: 16px;
    box-shadow: 0 1px 4px rgba(0,0,0,.08);
  }}
  .card.wide {{ grid-column: 1 / -1; }}
  .chart-div {{ width: 100%; height: 320px; }}
</style>
</head>
<body>

<header>
  <svg width="28" height="28" viewBox="0 0 32 32" fill="none">
    <rect width="14" height="14" fill="white" opacity=".9"/>
    <rect x="18" width="14" height="14" fill="white" opacity=".7"/>
    <rect y="18" width="14" height="14" fill="white" opacity=".7"/>
    <rect x="18" y="18" width="14" height="14" fill="white" opacity=".5"/>
  </svg>
  <h1>Dashboard Clients</h1>
  <span>Source : clients_nettoye.csv &nbsp;|&nbsp; {pd.Timestamp.today().strftime("%d/%m/%Y")}</span>
</header>

<div class="kpi-bar">
  <div class="kpi">
    <div class="kpi-label">Total clients</div>
    <div class="kpi-value">{total_clients}</div>
  </div>
  <div class="kpi orange">
    <div class="kpi-label">Salaire moyen</div>
    <div class="kpi-value">{salaire_moyen:,.0f} €</div>
  </div>
  <div class="kpi dark">
    <div class="kpi-label">Âge moyen</div>
    <div class="kpi-value">{age_moyen:.1f} ans</div>
  </div>
  <div class="kpi green">
    <div class="kpi-label">Villes représentées</div>
    <div class="kpi-value">{nb_villes}</div>
  </div>
</div>

<div class="charts">
  <div class="card wide">
    <div id="chart-ville" class="chart-div"></div>
  </div>
  <div class="card">
    <div id="chart-salaire" class="chart-div"></div>
  </div>
  <div class="card">
    <div id="chart-age" class="chart-div"></div>
  </div>
</div>

<script>
const villeData = {ville_json};
const salaireData = {salaire_json};
const ageData = {age_json};

Plotly.newPlot("chart-ville",  villeData.data,  {{...villeData.layout,  autosize: true}}, {{responsive: true}});
Plotly.newPlot("chart-salaire", salaireData.data, {{...salaireData.layout, autosize: true}}, {{responsive: true}});
Plotly.newPlot("chart-age",    ageData.data,    {{...ageData.layout,    autosize: true}}, {{responsive: true}});
</script>
</body>
</html>
"""

with open("dashboard_clients.html", "w", encoding="utf-8") as f:
    f.write(html)

print("Dashboard généré : dashboard_clients.html")
