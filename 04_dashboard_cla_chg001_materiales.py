"""
04_dashboard_cla_chg001_materiales.py
Genera el Dashboard 04: UTP+ Class – CHG-CLA-001 (Carga de Materiales y Almacenamiento Distribuido).
Fuente: hoja `CLA_CHG001_Materiales` de `data/Analisis_de_KPIs_UTP.xlsx`.
"""

import pandas as pd
from dashboard_utils import DATA_PATH, render_process_dashboard


def main():
    df = pd.read_excel(DATA_PATH, sheet_name="CLA_CHG001_Materiales", skiprows=3, nrows=12)
    ok_n = int((df["Cumple SLA"] == "Sí").sum())
    kpis = [
        (f"{df['Tiempo Carga (s)'].mean():.2f} s", "Promedio Carga"),
        ("≤ 15.00 s", "Meta SLA (Tabla 27)"),
        (f"{ok_n} / 12", "Pruebas Cumplen SLA"),
        (f"{df['Disponibilidad (%)'].mean():.2f}%", "Disponibilidad Prom."),
    ]
    render_process_dashboard(
        filename="04_CLA_CHG001_Materiales.png",
        title="UTP+ Class – CHG-CLA-001: Carga de Materiales y Almacenamiento (CI-CLA-001, 002, 007)",
        kpis=kpis,
        x_dates=df["Fecha Prueba"].tolist(),
        y_vals=df["Tiempo Carga (s)"].tolist(),
        sla_line=15.0,
        y_label="Segundos (s)",
        ok_count=ok_n,
        total_count=len(df),
        df_sub=df,
        cols=["ID Cambio / CI", "Fecha Prueba", "Tipo Material / Operación", "Tiempo Carga (s)", "Meta SLA (s)", "Cumple SLA"],
    )


if __name__ == "__main__":
    main()
