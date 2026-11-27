"""
05_dashboard_cla_chg002_cdn_recursos.py
Genera el Dashboard 05: UTP+ Class – CHG-CLA-002 (Acceso y Visualización de Recursos CDN).
Fuente: hoja `CLA_CHG002_CDN_Recursos` de `data/Analisis_de_KPIs_UTP.xlsx`.
"""

import pandas as pd
from dashboard_utils import DATA_PATH, render_process_dashboard


def main():
    df = pd.read_excel(DATA_PATH, sheet_name="CLA_CHG002_CDN_Recursos", skiprows=3, nrows=12)
    ok_n = int((df["Cumple SLA"] == "Sí").sum())
    kpis = [
        (f"{df['Tiempo Acceso (s)'].mean():.2f} s", "Promedio Acceso CDN"),
        ("≤ 3.00 s", "Meta SLA (Tabla 27)"),
        (f"{ok_n} / 12", "Pruebas Cumplen SLA"),
        (f"{df['Integración Zoom (%)'].mean():.2f}%", "Integración Zoom"),
    ]
    render_process_dashboard(
        filename="05_CLA_CHG002_CDN_Recursos.png",
        title="UTP+ Class – CHG-CLA-002: Acceso y Visualización de Recursos CDN (CI-CLA-001, 002, 003)",
        kpis=kpis,
        x_dates=df["Fecha Prueba"].tolist(),
        y_vals=df["Tiempo Acceso (s)"].tolist(),
        sla_line=3.0,
        y_label="Segundos (s)",
        ok_count=ok_n,
        total_count=len(df),
        df_sub=df,
        cols=["ID Cambio / CI", "Fecha Prueba", "Recurso Evaluado", "Tiempo Acceso (s)", "Meta SLA (s)", "Cumple SLA"],
    )


if __name__ == "__main__":
    main()
