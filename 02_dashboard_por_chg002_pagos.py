"""
02_dashboard_por_chg002_pagos.py
Genera el Dashboard 02: UTP+ Portal – CHG-POR-002 (Sincronización de Pagos APIs REST).
Fuente: hoja `POR_CHG002_Pagos` de `data/Analisis_de_KPIs_UTP.xlsx`.
"""

import pandas as pd
from dashboard_utils import DATA_PATH, render_process_dashboard


def main():
    df = pd.read_excel(DATA_PATH, sheet_name="POR_CHG002_Pagos", skiprows=3, nrows=12)
    ok_n = int((df["Cumple SLA"] == "Sí").sum())
    kpis = [
        (f"{df['Tiempo Sincronización (s)'].mean():.2f} s", "Promedio Sincronización"),
        ("≤ 60.00 s", "Meta SLA (Tabla 27)"),
        (f"{ok_n} / 12", "Pruebas Cumplen SLA"),
        (f"{int(round(ok_n / 12 * 100))}%", "Tasa Cumplimiento"),
    ]
    render_process_dashboard(
        filename="02_POR_CHG002_Pagos.png",
        title="UTP+ Portal – CHG-POR-002: Sincronización de Pagos APIs REST (CI-POR-002, 004, 005)",
        kpis=kpis,
        x_dates=df["Fecha Prueba"].tolist(),
        y_vals=df["Tiempo Sincronización (s)"].tolist(),
        sla_line=60,
        y_label="Segundos (s)",
        ok_count=ok_n,
        total_count=len(df),
        df_sub=df,
        cols=["ID Cambio / CI", "Fecha Prueba", "Canal de Pago", "Tiempo Sincronización (s)", "Meta SLA (s)", "Cumple SLA"],
    )


if __name__ == "__main__":
    main()
