import base64
import json
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
NB_PATH = os.path.join(BASE_DIR, "eda-video-game-sales.ipynb")
SCREENSHOTS_DIR = os.path.join(BASE_DIR, "screenshots")
MISTAKES_DIR = os.path.join(BASE_DIR, "mistakes_screenshots")
DATA_PHOTOS_DIR = os.path.join(BASE_DIR, "data_photos")

for d in (SCREENSHOTS_DIR, MISTAKES_DIR, DATA_PHOTOS_DIR):
    os.makedirs(d, exist_ok=True)

BLUE = "#2B5C8F"
TEAL = "#1B9E77"
CORAL = "#D95F02"
GRAY = "#6B7280"
LIGHT_GRAY = "#E5E7EB"
DARK = "#111827"

plt.rcParams["font.sans-serif"] = ["DejaVu Sans", "Arial"]
plt.rcParams["axes.edgecolor"] = "#D1D5DB"
plt.rcParams["axes.linewidth"] = 0.8
plt.rcParams["text.parse_math"] = False

# Exact verified data from eda-video-game-sales.ipynb
YEAR_SALES = {
    1980: 11.38, 1981: 35.77, 1982: 28.86, 1983: 16.79, 1984: 50.36,
    1985: 53.94, 1986: 37.07, 1987: 21.74, 1988: 47.22, 1989: 73.45,
    1990: 49.39, 1991: 32.23, 1992: 76.16, 1993: 45.98, 1994: 79.17,
    1995: 88.11, 1996: 199.15, 1997: 200.98, 1998: 256.47, 1999: 251.27,
    2000: 201.56, 2001: 331.47, 2002: 395.52, 2003: 357.85, 2004: 419.31,
    2005: 459.94, 2006: 521.04, 2007: 611.13, 2008: 678.90, 2009: 667.30,
    2010: 600.45, 2011: 515.99, 2012: 363.54, 2013: 368.11, 2014: 337.05,
    2015: 264.44, 2016: 70.93,
}

GENRE_SALES = [
    ("Action", 1722.87), ("Sports", 1309.24), ("Shooter", 1026.20),
    ("Role-Playing", 923.80), ("Platform", 829.15), ("Misc", 797.62),
    ("Racing", 726.77), ("Fighting", 444.05), ("Simulation", 389.87),
    ("Puzzle", 242.22), ("Adventure", 234.80), ("Strategy", 173.43),
]

PUBLISHER_SALES = [
    ("Nintendo", 1784.43), ("Electronic Arts", 1093.39), ("Activision", 721.41),
    ("Sony Computer Ent.", 607.28), ("Ubisoft", 473.25), ("Take-Two Interactive", 399.30),
    ("THQ", 340.44), ("Konami Digital Ent.", 278.56), ("Sega", 270.66),
    ("Namco Bandai Games", 253.65),
]

REGIONAL_MEANS = [
    ("North America (NA)", 0.2655 * 16323),
    ("Europe (EU)", 0.1476 * 16323),
    ("Japan (JP)", 0.07868 * 16323),
    ("Other Regions", 0.04834 * 16323),
]


def clean_axes(ax, axis="y"):
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(axis=axis, color=LIGHT_GRAY, linestyle="--", linewidth=0.6, alpha=0.85)
    ax.set_axisbelow(True)


def make_chart1_yearly_trend(out_path):
    years = sorted(YEAR_SALES.keys())
    vals = [YEAR_SALES[y] for y in years]

    fig, ax = plt.subplots(figsize=(10.5, 5.0), dpi=160)
    ax.plot(years, vals, marker="o", color=BLUE, linewidth=2.3, markersize=5)
    clean_axes(ax, "y")

    ax.scatter([2008], [YEAR_SALES[2008]], color=TEAL, s=95, zorder=5)
    ax.annotate(
        "Peak: 2008 (678.9M copies)\n2009 close behind (667.3M)",
        xy=(2008, YEAR_SALES[2008]),
        xytext=(1998.5, 650),
        arrowprops=dict(arrowstyle="->", color=TEAL, lw=1.2),
        fontsize=8.8,
        fontweight="bold",
        color=DARK,
        bbox=dict(boxstyle="round,pad=0.3", fc="#ECFDF5", ec=TEAL, lw=0.8),
    )
    ax.scatter([2016], [YEAR_SALES[2016]], color=CORAL, s=80, zorder=5)
    ax.annotate(
        "2016 is incomplete\n(70.9M partial data)",
        xy=(2016, YEAR_SALES[2016]),
        xytext=(2010.5, 130),
        arrowprops=dict(arrowstyle="->", color=CORAL, lw=1.2),
        fontsize=8.5,
        color=DARK,
        bbox=dict(boxstyle="round,pad=0.3", fc="#FFF7ED", ec=CORAL, lw=0.8),
    )

    ax.set_ylim(0, 760)
    ax.set_ylabel("Global Sales (Millions of Copies)", fontsize=9.5, color=DARK)
    fig.suptitle(
        "Global Video Game Sales Peaked in 2008–2009 at ~679M Copies/Year",
        fontsize=12.5,
        fontweight="bold",
        color=DARK,
        x=0.07,
        ha="left",
        y=0.96,
    )
    ax.set_title(
        "Annual Global Sales (Millions of Copies), 1980–2016  |  16,323 Games (vgsales.csv)",
        fontsize=9,
        color=GRAY,
        loc="left",
        pad=12,
    )
    plt.tight_layout(rect=[0, 0, 1, 0.92])
    fig.savefig(out_path, dpi=160)
    plt.close(fig)


def make_chart2_genre_sales(out_path):
    items = sorted(GENRE_SALES, key=lambda x: x[1])
    names = [k for k, _ in items]
    vals = [v for _, v in items]
    colors = [TEAL if v >= 1000 else (BLUE if v >= 400 else GRAY) for v in vals]

    fig, ax = plt.subplots(figsize=(10.5, 5.8), dpi=160)
    ax.barh(names, vals, color=colors, height=0.65)
    clean_axes(ax, "x")
    for i, v in enumerate(vals):
        ax.text(v + 20, i, f"{v:,.1f}M", va="center", fontsize=8.8, fontweight="bold" if v >= 1000 else "normal", color=DARK)

    ax.set_xlim(0, 2020)
    ax.set_xlabel("Global Sales (Millions of Copies)", fontsize=9.5, color=DARK)
    fig.suptitle(
        "Action, Sports, and Shooter Lead Global Video Game Sales (46% of Total)",
        fontsize=12.5,
        fontweight="bold",
        color=DARK,
        x=0.07,
        ha="left",
        y=0.97,
    )
    ax.set_title(
        "Total Global Sales by Genre (Millions of Copies), 1980–2016  |  Action alone exceeds 1.72B copies.",
        fontsize=8.8,
        color=GRAY,
        loc="left",
        pad=10,
    )
    plt.tight_layout(rect=[0, 0, 1, 0.93])
    fig.savefig(out_path, dpi=160)
    plt.close(fig)


def make_chart3_publishers(out_path):
    items = sorted(PUBLISHER_SALES, key=lambda x: x[1])
    names = [k for k, _ in items]
    vals = [v for _, v in items]
    colors = [TEAL if k == "Nintendo" else (BLUE if v >= 600 else GRAY) for k, v in items]

    fig, ax = plt.subplots(figsize=(10.5, 5.4), dpi=160)
    ax.barh(names, vals, color=colors, height=0.62)
    clean_axes(ax, "x")
    for i, v in enumerate(vals):
        ax.text(v + 25, i, f"{v:,.1f}M", va="center", fontsize=8.8, fontweight="bold" if v > 1000 else "normal", color=DARK)

    ax.set_xlim(0, 2080)
    ax.set_xlabel("Global Sales (Millions of Copies)", fontsize=9.5, color=DARK)
    fig.suptitle(
        "Nintendo Dominates Global Publishing With 1.78B Copies Sold (63% Ahead of EA)",
        fontsize=12,
        fontweight="bold",
        color=DARK,
        x=0.07,
        ha="left",
        y=0.96,
    )
    ax.set_title(
        "Top 10 Publishers by Global Sales (Millions of Copies), 1980–2016",
        fontsize=9,
        color=GRAY,
        loc="left",
        pad=12,
    )
    plt.tight_layout(rect=[0, 0, 1, 0.92])
    fig.savefig(out_path, dpi=160)
    plt.close(fig)


def make_chart4_regional_share(out_path):
    items = sorted(REGIONAL_MEANS, key=lambda x: x[1], reverse=True)
    names = [k for k, _ in items]
    vals = [v for _, v in items]
    tot = sum(vals)
    colors = [TEAL, BLUE, "#6366F1", GRAY]

    fig, ax = plt.subplots(figsize=(9.5, 4.6), dpi=160)
    bars = ax.bar(names, vals, color=colors, width=0.5)
    clean_axes(ax, "y")
    for bar, v in zip(bars, vals):
        pct = v / tot * 100
        ax.text(bar.get_x() + bar.get_width() / 2, v + 80, f"{v:,.0f}M\n({pct:.1f}%)", ha="center", va="bottom", fontsize=9, fontweight="bold", color=DARK)

    ax.set_ylim(0, 5200)
    ax.set_ylabel("Total Sales (Millions of Copies)", fontsize=9.5, color=DARK)
    fig.suptitle(
        "North America Accounts for Nearly Half (49.1%) of All Video Game Sales",
        fontsize=12.2,
        fontweight="bold",
        color=DARK,
        x=0.07,
        ha="left",
        y=0.96,
    )
    ax.set_title(
        "Regional Sales Share (Millions of Copies), 1980–2016  |  NA (49.1%) + EU (27.3%) = 76.4% of global market.",
        fontsize=8.8,
        color=GRAY,
        loc="left",
        pad=12,
    )
    plt.tight_layout(rect=[0, 0, 1, 0.92])
    fig.savefig(out_path, dpi=160)
    plt.close(fig)


def make_mistake_screenshots():
    # Mistake 1: Time series sorted by Sales instead of Year (actual bug in Cell 115-116!)
    sorted_by_sales = sorted(YEAR_SALES.items(), key=lambda x: x[1])
    yrs = [str(y) for y, _ in sorted_by_sales]
    vals = [v for _, v in sorted_by_sales]
    fig, ax = plt.subplots(figsize=(9, 5), dpi=150)
    ax.plot(yrs, vals, color="blue", marker="o")
    ax.tick_params(axis="x", rotation=90, labelsize=7)
    ax.set_ylabel("Global_Sales")
    ax.set_title("MISTAKE 1: Year Axis Sorted by Sales Instead of Chronological Order\n(Actual bug from Cell 115–116: 2016 appears between 1985 and 1989!)", fontsize=10, fontweight="bold", color="#991B1B")
    plt.tight_layout()
    fig.savefig(os.path.join(MISTAKES_DIR, "mistake_1_unsorted_timeline.png"), dpi=150)
    plt.close(fig)

    # Mistake 2: 12-Color Rainbow Genre Bar Chart with Vertical Overlapping Labels
    names = [k for k, _ in GENRE_SALES]
    vals = [v for _, v in GENRE_SALES]
    fig, ax = plt.subplots(figsize=(8.5, 5), dpi=150)
    rainbow = plt.cm.rainbow([i / 12.0 for i in range(12)])
    ax.bar(names, vals, color=rainbow, edgecolor="black")
    ax.grid(True, color="black", linewidth=1.1)
    ax.set_title("MISTAKE 2: 12 Rainbow Colors, Colliding X-Labels & Heavy Grid\nNo units, no timeframe, and rainbow colors add zero meaning", fontsize=10, fontweight="bold", color="#991B1B")
    plt.tight_layout()
    fig.savefig(os.path.join(MISTAKES_DIR, "mistake_2_rainbow_colliding_labels.png"), dpi=150)
    plt.close(fig)

    # Mistake 3: Truncated Y-Axis on Top 5 Publishers
    top5 = PUBLISHER_SALES[:5]
    fig, ax = plt.subplots(figsize=(8.5, 5), dpi=150)
    ax.bar([k for k, _ in top5], [v for _, v in top5], color=["red", "green", "blue", "orange", "purple"])
    ax.set_ylim(450, 1850)  # Truncated!
    ax.set_ylabel("Sales")
    ax.set_title("MISTAKE 3: Truncated Y-Axis (Starts at 450M)\nMakes Ubisoft (473M) look almost zero compared to Nintendo (1,784M)", fontsize=10, fontweight="bold", color="#991B1B")
    plt.tight_layout()
    fig.savefig(os.path.join(MISTAKES_DIR, "mistake_3_truncated_publisher_axis.png"), dpi=150)
    plt.close(fig)


def make_data_photos():
    # Photo 1: Dataset Profile & KPI Snapshot Card
    fig, ax = plt.subplots(figsize=(10.5, 5.2), dpi=160)
    ax.axis("off")
    ax.text(0.02, 0.92, "Video Game Sales (eda-video-game-sales.ipynb) — Profile & KPI Snapshot", fontsize=13.5, fontweight="bold", color=DARK)
    ax.text(0.02, 0.85, "16,323 Cleaned Games  |  10 Columns  |  1980–2016  |  Top Game: Wii Sports (82.74M copies)", fontsize=10, color=GRAY)

    kpis = [
        ("Total Global Sales", "8,820M", BLUE),
        ("Peak Year (2008)", "678.9M", TEAL),
        ("Top Genre", "Action (1.72B)", BLUE),
        ("Top Publisher", "Nintendo (1.78B)", TEAL),
        ("NA Share", "49.1%", CORAL),
    ]
    for i, (label, val, col) in enumerate(kpis):
        x0 = 0.02 + i * 0.195
        rect = plt.Rectangle((x0, 0.56), 0.175, 0.22, facecolor="#F9FAFB", edgecolor=col, linewidth=1.8)
        ax.add_patch(rect)
        ax.text(x0 + 0.0875, 0.69, val, ha="center", va="center", fontsize=11.5, fontweight="bold", color=col)
        ax.text(x0 + 0.0875, 0.60, label, ha="center", va="center", fontsize=8.8, color=GRAY)

    cols = ["Region / Metric", "Count", "Mean (M)", "Median (M)", "Max (M)", "Top Title"]
    tdata = [
        ["NA_Sales", "16,323", "0.2655", "0.0800", "41.49", "Wii Sports"],
        ["EU_Sales", "16,323", "0.1476", "0.0200", "29.02", "Wii Sports"],
        ["JP_Sales", "16,323", "0.0787", "0.0000", "10.22", "Pokemon Red/Blue"],
        ["Other_Sales", "16,323", "0.0483", "0.0100", "10.57", "GTA: San Andreas / Wii"],
        ["Global_Sales", "16,323", "0.5403", "0.1700", "82.74", "Wii Sports"],
    ]
    tbl = ax.table(cellText=tdata, colLabels=cols, loc="bottom", bbox=[0.02, 0.04, 0.96, 0.44])
    tbl.auto_set_font_size(False)
    tbl.set_fontsize(8.5)
    for (row_idx, _), cell in tbl.get_celld().items():
        if row_idx == 0:
            cell.set_facecolor(BLUE)
            cell.set_text_props(color="white", fontweight="bold")
        else:
            cell.set_facecolor("#FFFFFF" if row_idx % 2 else "#F3F4F6")
        cell.set_edgecolor("#E5E7EB")

    fig.savefig(os.path.join(DATA_PHOTOS_DIR, "data_photo_1_profile_summary.png"), dpi=160)
    plt.close(fig)

    # Photo 2: Extract 1 original plot from eda-video-game-sales.ipynb (Cell 99: Genre Global Sales)
    if os.path.exists(NB_PATH):
        with open(NB_PATH, "r", encoding="utf-8") as f:
            nb = json.load(f)
        for o in nb["cells"][99].get("outputs", []):
            if "data" in o and "image/png" in o["data"]:
                img_bytes = base64.b64decode(o["data"]["image/png"])
                with open(os.path.join(DATA_PHOTOS_DIR, "data_photo_2_original_notebook_plot.png"), "wb") as out_f:
                    out_f.write(img_bytes)
                break


def make_pdf_report(chart_paths, out_pdf):
    with PdfPages(out_pdf) as pdf:
        fig, ax = plt.subplots(figsize=(11, 8.5), dpi=150)
        ax.axis("off")
        ax.text(0.05, 0.92, "Video Game Sales — Visual Storytelling Report (1980–2016)", fontsize=19, fontweight="bold", color=BLUE)
        ax.text(0.05, 0.87, "Task 24: Data Visualization & Storytelling  |  Source: eda-video-game-sales.ipynb (16,323 Games)", fontsize=10.5, color=GRAY)

        story = [
            ("Executive Summary", "Across 16,323 video games (1980–2016), global sales totaled 8.82 billion copies, led by\nWii Sports (82.74M) and Super Mario Bros. (40.24M)."),
            ("1. Golden Era (2008–2009)", "Global sales peaked in 2008 (678.9M) and 2009 (667.3M), before declining in 2010–2015.\n2016 (70.9M) reflects incomplete data."),
            ("2. Top Genres", "Action (1,722.9M), Sports (1,309.2M), and Shooter (1,026.2M) account for 46% of all sales."),
            ("3. Publisher Dominance", "Nintendo (1,784.4M) leads all publishers—63% ahead of #2 Electronic Arts (1,093.4M)."),
            ("4. Regional Concentration", "North America (49.1%) and Europe (27.3%) generate 76.4% of global unit sales, while\nJapan contributes 14.6%."),
        ]
        y = 0.78
        for title, body in story:
            ax.text(0.05, y, title, fontsize=12, fontweight="bold", color=DARK)
            ax.text(0.05, y - 0.045, body, fontsize=10, color="#374151", va="top")
            y -= 0.14
        pdf.savefig(fig)
        plt.close(fig)

        for p in chart_paths:
            img = plt.imread(p)
            fig, ax = plt.subplots(figsize=(11, 6.5), dpi=150)
            ax.imshow(img)
            ax.axis("off")
            plt.tight_layout()
            pdf.savefig(fig)
            plt.close(fig)


def main():
    c1 = os.path.join(SCREENSHOTS_DIR, "chart_1_yearly_global_sales.png")
    c2 = os.path.join(SCREENSHOTS_DIR, "chart_2_genre_sales_ranked.png")
    c3 = os.path.join(SCREENSHOTS_DIR, "chart_3_top_publishers.png")
    c4 = os.path.join(SCREENSHOTS_DIR, "chart_4_regional_sales_share.png")

    make_chart1_yearly_trend(c1)
    make_chart2_genre_sales(c2)
    make_chart3_publishers(c3)
    make_chart4_regional_share(c4)
    make_mistake_screenshots()
    make_data_photos()
    make_pdf_report([c1, c2, c3, c4], os.path.join(BASE_DIR, "Video_Game_Sales_Visual_Report.pdf"))
    print("task24 visuals and PDF generated successfully!")


if __name__ == "__main__":
    main()
