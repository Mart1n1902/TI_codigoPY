"""
01_dashboard_por_chg001_carga_web.py
Genera el Dashboard 01: UTP+ Portal – CHG-POR-001 (Carga Inicial de Módulos Web).
Fuente: hoja `POR_CHG001_CargaWeb` de `data/Analisis_de_KPIs_UTP.xlsx`.
"""

import pandas as pd
from dashboard_utils import DATA_PATH, render_process_dashboard


def main():
    df = pd.read_excel(DATA_PATH, sheet_name="POR_CHG001_CargaWeb", skiprows=3, nrows=12)
    kpis = [
        (f"{df['Tiempo Carga (s)'].mean():.2f} s", "Promedio Carga Web"),
        ("≤ 2.00 s", "Meta SLA (Tabla 27)"),
        (f"{(df['Cumple SLA'] == 'Sí').sum()} / 12", "Pruebas Cumplen SLA"),
        (f"{df['Disponibilidad (%)'].mean():.2f}%", "Disponibilidad Prom."),
    ]
    render_process_dashboard(
        filename="01_POR_CHG001_CargaWeb.png",
        title="UTP+ Portal – CHG-POR-001: Carga Inicial de Módulos Web (CI-POR-001, 007, 008)",
        kpis=kpis,
        x_dates=df["Fecha Prueba"].tolist(),
        y_vals=df["Tiempo Carga (s)"].tolist(),
        sla_line=2.0,
        y_label="Segundos (s)",
        ok_count=int((df["Cumple SLA"] == "Sí").sum()),
        total_count=len(df),
        df_sub=df,
        cols=["ID Cambio / CI", "Fecha Prueba", "Dispositivo / Escenario", "Tiempo Carga (s)", "Meta SLA (s)", "Cumple SLA"],
    )


if __name__ == "__main__":
    main()
