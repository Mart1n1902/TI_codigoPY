"""
03_dashboard_por_chg003_sae.py
Genera el Dashboard 03: UTP+ Portal – CHG-POR-003 (Confirmación de Solicitudes SAE).
Fuente: hoja `POR_CHG003_SAE` de `data/Analisis_de_KPIs_UTP.xlsx`.
"""

import pandas as pd
from dashboard_utils import DATA_PATH, render_process_dashboard


def main():
    df = pd.read_excel(DATA_PATH, sheet_name="POR_CHG003_SAE", skiprows=3, nrows=12)
    ok_n = int((df["Cumple SLA"] == "Sí").sum())
    kpis = [
        (f"{df['Tiempo Confirmación (s)'].mean():.2f} s", "Promedio Confirmación"),
        ("≤ 10.00 s", "Meta SLA (Tabla 27)"),
        (f"{ok_n} / 12", "Pruebas Cumplen SLA"),
        (f"{int(round(ok_n / 12 * 100))}%", "Tasa Cumplimiento"),
    ]
    render_process_dashboard(
        filename="03_POR_CHG003_SAE.png",
        title="UTP+ Portal – CHG-POR-003: Confirmación de Solicitudes SAE (CI-POR-001, 002, 006)",
        kpis=kpis,
        x_dates=df["Fecha Prueba"].tolist(),
        y_vals=df["Tiempo Confirmación (s)"].tolist(),
        sla_line=10.0,
        y_label="Segundos (s)",
        ok_count=ok_n,
        total_count=len(df),
        df_sub=df,
        cols=["ID Cambio / CI", "Fecha Prueba", "Tipo Solicitud SAE", "Tiempo Confirmación (s)", "Meta SLA (s)", "Cumple SLA"],
    )


if __name__ == "__main__":
    main()
