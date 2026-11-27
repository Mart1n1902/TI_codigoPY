"""
08_dashboard_resumen_general.py
Genera el Dashboard 08: Resumen General — Cumplimiento de KPIs por Servicio y Proceso.
Fuente: hoja `Resumen_General` de `data/Analisis_de_KPIs_UTP.xlsx`.
"""

import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
from dashboard_utils import DATA_PATH, IMG_DIR


def main():
    d_res = pd.read_excel(DATA_PATH, sheet_name="Resumen_General", skiprows=3, nrows=7)

    fig = plt.figure(figsize=(12, 6.8), dpi=160, facecolor="#F3F4F6")
    gs = gridspec.GridSpec(2, 2, height_ratios=[1.2, 1.5], hspace=0.35, wspace=0.28,
                           left=0.05, right=0.97, top=0.90, bottom=0.06)
    fig.suptitle("Resumen General — Cumplimiento de KPIs por Servicio y Proceso (UTP+ Portal y UTP+ Class)",
                 fontsize=12.5, fontweight="bold", color="#1F2937", x=0.05, ha="left", y=0.96)

    ax_rt = fig.add_subplot(gs[0, :])
    ax_rt.axis("off")
    col_w = [0.10, 0.23, 0.14, 0.14, 0.11, 0.09, 0.09, 0.10]
    tbl = ax_rt.table(cellText=d_res.values, colLabels=d_res.columns, colWidths=col_w, loc="center", cellLoc="center")
    tbl.auto_set_font_size(False)
    tbl.set_fontsize(7.2)
    tbl.scale(1, 1.45)
    for (r, c), cell in tbl.get_celld().items():
        cell.set_edgecolor("#D1D5DB")
        if r == 0:
            cell.set_facecolor("#C0392B")
            cell.set_text_props(color="white", weight="bold")
        else:
            cell.set_facecolor("#FFFFFF" if r % 2 == 1 else "#F9FAFB")

    ax_rd = fig.add_subplot(gs[1, 0])
    ax_rd.set_facecolor("#FFFFFF")
    c_ok = int((d_res["Estado KPI"] == "Cumple").sum())
    c_pr = int((d_res["Estado KPI"] == "Cumple promedio").sum())
    wedges, _ = ax_rd.pie([c_ok, c_pr], colors=["#0078D4", "#F59E0B"], startangle=90,
                          wedgeprops=dict(width=0.38, edgecolor="white"))
    ax_rd.text(0, 0, f"{c_ok}/{len(d_res)}\n({int(round(c_ok / len(d_res) * 100))}%)",
               ha="center", va="center", fontsize=12, fontweight="bold", color="#111827")
    ax_rd.set_title("Cumplimiento Estricto de KPIs", fontsize=10, fontweight="bold", color="#1F2937")
    ax_rd.legend(wedges, [f"Cumple ({c_ok})", f"Cumple promedio / Alerta ({c_pr})"],
                 loc="lower center", bbox_to_anchor=(0.5, -0.12), ncol=2, fontsize=8, frameon=False)

    ax_rb = fig.add_subplot(gs[1, 1])
    ax_rb.set_facecolor("#FFFFFF")
    pcts = [float(str(s).split("(")[1].replace("%)", "")) for s in d_res["Cumplimiento"]]
    labels_short = [
        "Portal CHG-001 (Carga Web)",
        "Portal CHG-002 (Pagos)",
        "Portal CHG-003 (SAE)",
        "Class CHG-001 (Materiales)",
        "Class CHG-002 (CDN)",
        "Incidentes SLA (Ambos)",
        "Satisfacción CSAT (Global)",
    ]
    bar_colors = ["#0078D4", "#0078D4", "#0078D4", "#10B981", "#10B981", "#F59E0B", "#6366F1"]
    y_pos = np.arange(len(labels_short))
    ax_rb.barh(y_pos, pcts, color=bar_colors, height=0.62)
    ax_rb.set_yticks(y_pos)
    ax_rb.set_yticklabels(labels_short, fontsize=8)
    ax_rb.invert_yaxis()
    ax_rb.set_xlim(0, 112)
    ax_rb.set_xlabel("% Pruebas / Grupos dentro del SLA", fontsize=8.5)
    ax_rb.set_title("Tasa de Cumplimiento por Proceso (%)", fontsize=10, fontweight="bold", color="#1F2937")
    for i, v in enumerate(pcts):
        ax_rb.text(v + 1.5, i, f"{int(round(v))}%", va="center", fontsize=8, color="#1F2937")
    ax_rb.grid(axis="x", linestyle=":", alpha=0.6)

    out_path = os.path.join(IMG_DIR, "08_Resumen_General_UTP.png")
    plt.savefig(out_path, dpi=160)
    plt.close(fig)
    print(f"[OK] Dashboard generado: {out_path}")


if __name__ == "__main__":
    main()
