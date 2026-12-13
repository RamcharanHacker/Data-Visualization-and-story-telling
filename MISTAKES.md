# Data Visualization Mistakes (`task24` — Video Game Sales)

Below are three mistakes (including an actual sorting bug from `eda-video-game-sales.ipynb`), with screenshots in `mistakes_screenshots/`.

---

## Mistake 1: Sorting a Time Series by Sales Instead of Year
- **Screenshot:** `mistakes_screenshots/mistake_1_unsorted_timeline.png`
- **What Went Wrong:** In `eda-video-game-sales.ipynb` (Cells 115–116), `df_global` was sorted by `Global_Sales` ascending before plotting `Year` on the x-axis. As a result, **2016** appears between **1985** and **1989**, completely destroying chronological order.

![Mistake 1 - Unsorted Timeline](mistakes_screenshots/mistake_1_unsorted_timeline.png)

---

## Mistake 2: 12 Rainbow Colors, Heavy Gridlines & Colliding Labels
- **Screenshot:** `mistakes_screenshots/mistake_2_rainbow_colliding_labels.png`
- **What Went Wrong:** Vertical bars for 12 Genres cause x-axis labels to collide, 12 rainbow colors add zero meaning, and heavy black gridlines plus missing units/timeframe clutter the chart.

![Mistake 2 - Rainbow and Colliding Labels](mistakes_screenshots/mistake_2_rainbow_colliding_labels.png)

---

## Mistake 3: Truncated Y-Axis on Top Publishers
- **Screenshot:** `mistakes_screenshots/mistake_3_truncated_publisher_axis.png`
- **What Went Wrong:** Starting the Y-axis at **450M** instead of **0M** makes Ubisoft (**473M**) look almost zero compared to Nintendo (**1,784M**).

![Mistake 3 - Truncated Publisher Axis](mistakes_screenshots/mistake_3_truncated_publisher_axis.png)
