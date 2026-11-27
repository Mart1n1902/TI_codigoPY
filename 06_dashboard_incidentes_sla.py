"""
06_dashboard_incidentes_sla.py
Genera el Dashboard 06: Incidentes Resueltos en Tiempo (UTP+ Portal y UTP+ Class).
Fuente: hoja `Incidentes_SLA` de `data/Analisis_de_KPIs_UTP.xlsx`.
"""

import pandas as pd
from dashboard_utils import DATA_PATH, render_process_dashboard


def main():
    df = pd.read_excel(DATA_PATH, sheet_name="Incidentes_SLA", skiprows=3, nrows=12)
    ok_n = int((df["Cumple SLA"] == "Sí").sum())
    kpis = [
        (f"{df['T. Respuesta (min)'].mean():.2f} min", "Promedio Respuesta P1"),
        (f"{df['T. Resolución (min)'].mean():.2f} min", "Promedio Resolución"),
        ("≤15m / ≤120-60m", "Metas SLA (Tabla 37)"),
        (f"{ok_n} / 12", "Incidentes en SLA"),
    ]
    render_process_dashboard(
        filename="06_Incidentes_SLA_Ambos.png",
        title="Incidentes Resueltos en Tiempo — UTP+ Portal y UTP+ Class (CI-POR-009 / CI-CLA-009)",
        kpis=kpis,
        x_dates=df["Fecha Prueba"].tolist(),
        y_vals=df["T. Respuesta (min)"].tolist(),
        sla_line=15,
        y_label="Respuesta (min)",
        ok_count=ok_n,
        total_count=len(df),
        df_sub=df,
        cols=["ID Incidente / CI", "Fecha Prueba", "Servicio", "T. Respuesta (min)", "T. Resolución (min)", "Cumple SLA"],
    )


if __name__ == "__main__":
    main()
