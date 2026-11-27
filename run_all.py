"""
run_all.py
Ejecuta en orden la generación del libro Excel detallado y los 8 scripts individuales de dashboards KPI.
"""

import os
import subprocess
import sys

SCRIPTS_DIR = os.path.dirname(os.path.abspath(__file__))

SCRIPTS = [
    "00_generar_excel_detallado.py",
    "01_dashboard_por_chg001_carga_web.py",
    "02_dashboard_por_chg002_pagos.py",
    "03_dashboard_por_chg003_sae.py",
    "04_dashboard_cla_chg001_materiales.py",
    "05_dashboard_cla_chg002_cdn_recursos.py",
    "06_dashboard_incidentes_sla.py",
    "07_dashboard_satisfaccion_csat.py",
    "08_dashboard_resumen_general.py",
]


def main():
    for script in SCRIPTS:
        path = os.path.join(SCRIPTS_DIR, script)
        print(f"==> Ejecutando {script}...")
        res = subprocess.run([sys.executable, path], check=True)
        if res.returncode != 0:
            sys.exit(res.returncode)
    print("\n[COMPLETADO] Excel detallado y 8 dashboards generados correctamente.")


if __name__ == "__main__":
    main()
