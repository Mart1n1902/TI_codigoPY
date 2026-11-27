"""
07_dashboard_satisfaccion_csat.py
Genera el Dashboard 07: Evaluación de Satisfacción del Usuario (CSAT — 250 encuestados).
Fuente: hoja `Satisfaccion_CSAT` de `data/Analisis_de_KPIs_UTP.xlsx`.
"""

import pandas as pd
from dashboard_utils import DATA_PATH, render_process_dashboard


def main():
    df = pd.read_excel(DATA_PATH, sheet_name="Satisfaccion_CSAT", skiprows=3, nrows=10)
    ok_n = int((df["Cumple SLA"] == "Sí").sum())
    kpis = [
        (f"{df['CSAT Global (1-5)'].mean():.2f} / 5", "CSAT Global Promedio"),
        (f"{df['CSAT UTP+ Portal'].mean():.2f} / 5", "CSAT UTP+ Portal"),
        (f"{df['CSAT UTP+ Class'].mean():.2f} / 5", "CSAT UTP+ Class"),
        (f"{ok_n} / 10", "Grupos Cumplen (≥ 4.5)"),
    ]
    render_process_dashboard(
        filename="07_Satisfaccion_CSAT.png",
        title="Satisfacción del Usuario (CSAT) — UTP+ Portal y UTP+ Class (250 Encuestados)",
        kpis=kpis,
        x_dates=df["Fecha Encuesta"].tolist(),
        y_vals=df["CSAT Global (1-5)"].tolist(),
        sla_line=4.5,
        y_label="Puntaje CSAT (1-5)",
        ok_count=ok_n,
        total_count=len(df),
        df_sub=df,
        cols=["Grupo Piloto / CI", "Fecha Encuesta", "CSAT UTP+ Portal", "CSAT UTP+ Class", "CSAT Global (1-5)", "Cumple SLA"],
    )


if __name__ == "__main__":
    main()
