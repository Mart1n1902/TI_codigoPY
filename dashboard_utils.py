"""
dashboard_utils.py
Funciones reutilizables de visualización con matplotlib para los dashboards KPI de la UTP.
"""

import os
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec

plt.rcParams["font.family"] = "DejaVu Sans"

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_PATH = os.path.join(ROOT_DIR, "data", "Analisis_de_KPIs_UTP.xlsx")
IMG_DIR = os.path.join(ROOT_DIR, "dashboards")
os.makedirs(IMG_DIR, exist_ok=True)


def render_process_dashboard(filename, title, kpis, x_dates, y_vals, sla_line, y_label,
                             ok_count, total_count, df_sub, cols):
    """Renderiza un dashboard estilo Power BI (tarjetas KPI, línea temporal, dona SLA y tabla)."""
    fig = plt.figure(figsize=(12, 6.8), dpi=160, facecolor="#F3F4F6")
    gs = gridspec.GridSpec(3, 4, height_ratios=[0.95, 2.25, 1.85], hspace=0.42, wspace=0.28,
                           left=0.05, right=0.97, top=0.90, bottom=0.05)
    fig.suptitle(title, fontsize=12.5, fontweight="bold", color="#1F2937", x=0.05, ha="left", y=0.96)

    for i, (val_str, lbl_str) in enumerate(kpis):
        ax_k = fig.add_subplot(gs[0, i])
        ax_k.set_facecolor("#FFFFFF")
        for sp in ax_k.spines.values():
            sp.set_edgecolor("#E5E7EB")
        ax_k.set_xticks([])
        ax_k.set_yticks([])
        ax_k.text(0.5, 0.62, val_str, ha="center", va="center", fontsize=15.5, fontweight="bold", color="#111827")
        ax_k.text(0.5, 0.22, lbl_str, ha="center", va="center", fontsize=8.5, color="#4B5563")

    ax_l = fig.add_subplot(gs[1, :3])
    ax_l.set_facecolor("#FFFFFF")
    x = np.arange(len(y_vals))
    ax_l.plot(x, y_vals, marker="o", linewidth=2.2, markersize=5.5, color="#0078D4", label="Valor medido (pruebas)")
    ax_l.axhline(sla_line, color="#E81123", linestyle="--", linewidth=1.6, label=f"Meta SLA ({sla_line})")
    ax_l.set_xticks(x)
    ax_l.set_xticklabels([str(d)[:5] for d in x_dates], fontsize=8, color="#374151")
    ax_l.set_ylabel(y_label, fontsize=8.5, color="#374151")
    ax_l.set_title("Evolución en Cronograma de Pruebas Piloto (Tabla 28: 01/11 – 11/11/2026)",
                   fontsize=9.5, fontweight="bold", color="#1F2937", loc="left")
    ax_l.grid(axis="y", linestyle=":", alpha=0.6)
    ax_l.legend(fontsize=8, loc="upper right", frameon=True)

    ax_d = fig.add_subplot(gs[1, 3])
    ax_d.set_facecolor("#FFFFFF")
    no_count = total_count - ok_count
    sizes = [ok_count, no_count] if no_count > 0 else [ok_count]
    colors = ["#0078D4", "#E81123"] if no_count > 0 else ["#0078D4"]
    wedges, _ = ax_d.pie(sizes, colors=colors, startangle=90, wedgeprops=dict(width=0.38, edgecolor="white"))
    pct = int(round((ok_count / float(total_count)) * 100))
    ax_d.text(0, 0, f"{pct}%\nCumple", ha="center", va="center", fontsize=11, fontweight="bold", color="#111827")
    ax_d.set_title("Cumplimiento SLA", fontsize=9.5, fontweight="bold", color="#1F2937")
    if no_count > 0:
        ax_d.legend(wedges, [f"Sí ({ok_count})", f"No ({no_count})"], loc="lower center",
                    bbox_to_anchor=(0.5, -0.15), ncol=2, fontsize=7.5, frameon=False)
    else:
        ax_d.legend(wedges, [f"Sí ({ok_count})"], loc="lower center",
                    bbox_to_anchor=(0.5, -0.15), ncol=1, fontsize=7.5, frameon=False)

    ax_t = fig.add_subplot(gs[2, :])
    ax_t.axis("off")
    sub = df_sub[cols].head(8)
    col_w = [0.19, 0.11, 0.34, 0.13, 0.12, 0.11] if len(cols) == 6 else None
    tbl = ax_t.table(cellText=sub.values, colLabels=sub.columns, colWidths=col_w, loc="center", cellLoc="center")
    tbl.auto_set_font_size(False)
    tbl.set_fontsize(7.1)
    tbl.scale(1, 1.25)
    for (r, c), cell in tbl.get_celld().items():
        cell.set_edgecolor("#D1D5DB")
        if r == 0:
            cell.set_facecolor("#E67E22")
            cell.set_text_props(color="white", weight="bold")
        else:
            cell.set_facecolor("#FFFFFF" if r % 2 == 1 else "#F9FAFB")

    out_path = os.path.join(IMG_DIR, filename)
    plt.savefig(out_path, dpi=160)
    plt.close(fig)
    print(f"[OK] Dashboard generado: {out_path}")
