# Task 24: Data Visualization & Storytelling — Video Game Sales (`eda-video-game-sales.ipynb`)

## Objective
Transform the exploratory analysis in `eda-video-game-sales.ipynb` (`vgsales.csv`, 16,323 cleaned games from 1980–2016) into clean, honest, insight-driven visualizations and an executive PDF report.

## Tools Used
- **Tableau Public / Power BI Desktop** (ready for interactive dashboarding)
- **Python (`matplotlib`, `json`, `eda-video-game-sales.ipynb`)** for reproducible charts, mistake/solution comparisons, and PDF export (`generate_visuals_task24.py`)

## Repository Contents
| File / Folder | Description |
| :--- | :--- |
| `eda-video-game-sales.ipynb` | Original R Jupyter Notebook with exploratory analysis on `vgsales.csv` |
| `Video_Game_Sales_Visual_Report.pdf` | Multi-page PDF visual report with Executive Storyboard + 4 clean charts |
| `SUMMARY.md` | Complete dataset profile, summary metrics, storyboard, and interview Q&As |
| `MISTAKES.md` | 3 visualization mistakes (including the unsorted Year axis bug) with screenshots |
| `SOLUTIONS.md` | Complete solutions showing how each mistake was fixed |
| `Mistakes_and_Solutions.xlsx` | Excel workbook summarizing all mistakes, fixes, and a short summary tab |
| `DATA_PHOTOS.md` | Visual gallery of dataset snapshots (`data_photos/`) and clean charts (`screenshots/`) |
| `generate_visuals_task24.py` | Python script generating all charts, mistake screenshots, data photos, and the PDF |
| `screenshots/` | Clean storytelling PNG charts |
| `mistakes_screenshots/` | PNG examples of common visualization mistakes |
| `data_photos/` | Dataset profile card & original notebook plot snapshot |

## Key Business Insights
1. **2008–2009 Peak Era:** Global sales peaked in **2008 (678.9M copies)** and **2009 (667.3M)**, with **2016 (70.9M)** reflecting incomplete data.
2. **Top 3 Genres = 46% of Sales:** **Action (1,722.9M)**, **Sports (1,309.2M)**, and **Shooter (1,026.2M)** lead the 8.82B total copies sold.
3. **Nintendo Leads Publishing:** **Nintendo (1,784.4M)** outsells #2 **Electronic Arts (1,093.4M)** by 63%.
4. **Regional Concentration:** **North America (49.1%)** and **Europe (27.3%)** generate **76.4%** of global sales, followed by Japan (**14.6%**).
