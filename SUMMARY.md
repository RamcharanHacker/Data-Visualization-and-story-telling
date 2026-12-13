# Complete Summary — Video Game Sales (`eda-video-game-sales.ipynb`)

## 1. Dataset Profile
- **Source:** `vgsales.csv` (games with >100,000 copies sold, scraped from vgchartz.com)
- **Cleaned Rows & Columns:** **16,323 games** (after removing 271 rows with invalid/NaN `Year`), **10 columns** (`Rank` dropped)
- **Time Period:** **1980 to 2016** (2016 is partial/incomplete)
- **Columns:**
  - Categorical: `Name`, `Platform`, `Year`, `Genre` (12 genres), `Publisher`
  - Measures (Millions of Copies): `NA_Sales`, `EU_Sales`, `JP_Sales`, `Other_Sales`, `Global_Sales`

---

## 2. Key Metrics (`summary(data)`)
| Region / Metric | Mean (M) | Median (M) | Max (M) | Top Game |
| :--- | :---: | :---: | :---: | :--- |
| **NA_Sales** | 0.2655 | 0.0800 | 41.49 | Wii Sports |
| **EU_Sales** | 0.1476 | 0.0200 | 29.02 | Wii Sports |
| **JP_Sales** | 0.0787 | 0.0000 | 10.22 | Pokemon Red/Pokemon Blue |
| **Other_Sales** | 0.0483 | 0.0100 | 10.57 | — |
| **Global_Sales** | 0.5403 | 0.1700 | 82.74 | Wii Sports |

- **Total Global Sales:** **8,820.02M copies** (~8.82 billion)
- **Top 3 Genres:** Action (`1,722.87M`), Sports (`1,309.24M`), Shooter (`1,026.20M`)
- **Top 3 Publishers:** Nintendo (`1,784.43M`), Electronic Arts (`1,093.39M`), Activision (`721.41M`)

---

## 3. Storyboard Flow
1. **KPI Banner:** 8.82B Copies Sold | 16,323 Games | Peak Year 2008 (678.9M) | Top Genre: Action | Top Publisher: Nintendo.
2. **Act 1 (Historical Trend):** Growth from 1980 to the 2008–2009 peak, with 2016 flagged as partial (`chart_1_yearly_global_sales.png`).
3. **Act 2 (Genre & Publisher Leaders):** Action/Sports/Shooter (`chart_2_genre_sales_ranked.png`) and Nintendo's lead (`chart_3_top_publishers.png`).
4. **Act 3 (Regional Share):** NA (49.1%) + EU (27.3%) = 76.4% (`chart_4_regional_sales_share.png`).

---

## 4. Interview Q&A Quick Prep
1. **Importance of data visualization:** Turns large tables (like 16,323 games) into instant visual patterns for faster decisions.
2. **Pie vs. bar chart:** Use bar charts for >3–4 categories (like 12 Genres or 10 Publishers); reserve pie charts for 2–4 simple part-to-whole splits.
3. **Making visuals engaging:** Use insight titles, highlight only the top performers in an accent color, and annotate key peaks.
4. **Data storytelling:** Combining data, visuals, and narrative to explain *what* happened, *why*, and *what to do next*.
5. **Avoiding misleading visuals:** Keep time axes chronological, start bar axes at zero, and flag incomplete years (like 2016).
6. **Dashboard best practices:** KPIs at top, logical top-left to bottom-right flow, minimal clutter/gridlines, and clear units.
7. **Tools used:** Tableau Public / Power BI Desktop for dashboards, plus R (`ggplot2`) and Python (`matplotlib`) for analysis and reproducible visuals.
