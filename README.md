# Melbourne Pedestrian Activity: Weekday Patterns and Hybrid Work

An analysis of hourly foot traffic from the City of Melbourne's Pedestrian Counting System, January 2025 to November 2026. I cleaned the data with Python, answered the questions with SQL (SQLite), and built a dashboard in Tableau Public.

**Live dashboard:** https://public.tableau.com/views/Book1_17980930798560/Dashboard1

[![Dashboard](dashboard.png)](https://public.tableau.com/views/Book1_17980930798560/Dashboard1)

## Question
How do weekday and hourly patterns of foot traffic in Melbourne's CBD reflect hybrid work, which places are busiest, and is 2026 busier or quieter than 2025?

## Data
- Source: City of Melbourne Open Data, Pedestrian Counting System (monthly counts per hour) and Pedestrian Counting System - Sensor Locations, from the City of Melbourne Open Data portal (data.melbourne.vic.gov.au)
- Licence / attribution: Data provided by the City of Melbourne. The same dataset is listed on DataVic (https://discover.data.vic.gov.au/dataset/pedestrian-counting-system-counts-per-hour), where its licence is shown only as "other-open", which is not a specific named licence. I have credited the source and used the data only for this non-commercial portfolio analysis. Check the dataset pages for current terms before reusing the data.
- Raw file coverage: 24 Dec 2024 to 23 Dec 2026 (1,635,608 hourly rows, 102 sensors with counts)
- Analysis window: 1 Jan 2025 to 30 Nov 2026 (full calendar months only)

## What is in this repository
| File | Contents |
|---|---|
| `01_explore.py` | Checks the raw files (columns, missing values, duplicates, date range) |
| `02_clean_and_load.py` | Cleans the data and loads it into SQLite |
| `queries.sql` and `run_queries.py` | The SQL questions, and a script that runs them |
| `03_export_for_tableau.py` | Creates the small summary tables used in Tableau |
| `tableau_*.csv` | The three summary tables behind the dashboard |
| `dashboard.png` | Screenshot of the dashboard |

## Method
1. **Explored the raw data** (`01_explore.py`): checked columns, types, missing values, duplicates and date range. There were no duplicate rows and almost no zero counts. Two locations (28 and 78) had counts but were missing from the sensor file.
2. **Cleaned the data in Python** (`02_clean_and_load.py`):
   - Kept full calendar months only, because the file starts mid-month (24 Dec 2024) and the last month is incomplete.
   - Flagged sensors with at least 90% of the window's hours as "complete", so sensors installed or removed part way through do not distort comparisons (77 of 102 sensors met this).
   - Used `location_id` as the key, because sensor names are not unique.
   - Added year, month, day of week and weekend columns for grouping.
3. **Loaded into SQLite and queried** (`queries.sql`, `run_queries.py`): average counts by day of week, busiest sensors, 8am versus 5pm counts by day, weekend share by sensor, 2026 versus 2025 by month, and the highest hourly counts.
4. **Built a dashboard in Tableau Public:** [Melbourne pedestrian activity dashboard](https://public.tableau.com/views/Book1_17980930798560/Dashboard1) (`03_export_for_tableau.py` exports the small summary tables it uses).

## Findings
- **Busiest locations:** The busiest sensors over the window were Flinders La-Swanston St (West), Town Hall (West) and Southbank Promenade. Two are on the Swanston Street spine of the CBD (Flinders Lane, close to Flinders Street Station, and the Town Hall) and the third is on the Yarra riverfront near Princes Bridge, so they sit on the main walking routes through the centre of the city.
- **Weekday mornings:** At 8am, average counts per sensor were about 605-620 on Tuesday to Thursday, but about 500 on Monday and about 450 on Friday. That is roughly 19% lower on Monday and 27% lower on Friday than the Tuesday to Thursday average. Weekend mornings were much quieter, at about 170-190.
- **Evenings:** At 5pm, counts were highest on Thursday (about 1,023) and lowest on Sunday (about 657). Saturday at 5pm (about 840) was almost as busy as Monday at 5pm (about 848), which suggests leisure traffic matters at the weekend, not only commuting.
- **Overall:** Averaged across all 24 hours, Friday and Saturday were the busiest days and Sunday and Monday the quietest, which shows why looking at specific hours tells a different story from one daily average.
- **Weekend leisure spots:** Across the sensors with good coverage, weekends made up 28.4% of all traffic. The sensors with the highest weekend share (35-38%) were all outdoors, and most were at dining, market, arts, waterfront or convention areas, such as Lygon St (West), Chinatown-Lt Bourke St (South), QV Market-Peel St, Hamer Hall Entrance and the Melbourne Convention Exhibition Centre. This suggests these places are driven more by leisure and events than by commuting.
- **2026 versus 2025:** Comparing January to November, total traffic at the complete sensors was about 1.4% higher in 2026. The year started stronger (most months up 3-6% on 2025), but August (-2.9%), October (-3.3%) and November (-4.4%) were lower. The data cannot show why.
- **Peak hours:** The 15 highest hourly counts were roughly 7,800 to 11,100 people in a single hour, many times the usual figure for that sensor, weekday and hour. They were surrounded by normal counts, and several appeared at two neighbouring sensors at once, so they look like real crowds at large events, not sensor faults. Event listings match most of them:
  - 26 Dec 2025 (Federation Square Bridge): the Boxing Day Test at the MCG, which had a record cricket crowd of 94,199 on day one. Counts peaked at 9am (10,140) and again at 6pm (11,113).
  - 13 Jul 2025, 7am (two Docklands sensors): Run Melbourne, a mass-participation run through the city, Docklands and Southbank.
  - 6 Apr 2025 and 29 Mar 2026, 9am Sunday (Southbank Promenade and Hamer Hall Entrance): Run for the Kids, held on both dates.
  - 27 Sep 2025 (Birrarung Marr): AFL Grand Final day at the MCG. The 2026 Grand Final was scheduled for 26 Sep 2026, which matches the evening peak at the same sensor.
  - Two spikes I could not explain: 11 Sep 2026 at Federation Square Bridge (bursts at 8am and 1-2pm) and 17 Jun 2026 at 10pm (two sensors with almost identical counts).

## Limitations
- The data covers only two years, so it cannot show longer trends such as recovery after 2020.
- Sensors were added, moved or upgraded over time, and only 77 of 102 sensors had enough coverage for comparisons.
- The 2026 versus 2025 comparison uses only sensors with enough data across the whole window, but weather, events, public holidays and construction can still move a month's total by a few percent.
- Lower Monday and Friday morning counts are consistent with hybrid work patterns, but this data cannot prove the cause. Weather, public holidays, events and sensor changes could also affect counts.
- Two locations (28 and 78) have counts but no location details, so they cannot be placed on a map.
- Event days produce very large spikes, so averages include them. I did not remove them.
- Counts measure people passing a sensor, not unique people.

## How to reproduce
1. Download the two City of Melbourne Open Data files (Pedestrian Counting System monthly counts per hour, and sensor locations) as CSVs into a `data/` folder. They are not included here because of their size.
2. Install the requirement: `pip install pandas`
3. (Optional) Explore a file: `python 01_explore.py data/<file>.csv`
4. Clean and load into SQLite: `python 02_clean_and_load.py` (the analysis window is set by `WINDOW_START` and `WINDOW_END` at the top of the script, so change those if you download newer data)
5. Run the queries in `queries.sql` with `python run_queries.py`
6. Export the Tableau tables: `python 03_export_for_tableau.py`

## What I would do next
- Add weather or public holiday data to separate those effects from work patterns.
- Compare indoor and outdoor sensors, or commuter hubs against leisure areas.
