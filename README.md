# Melbourne Pedestrian Activity: Weekday Patterns and Hybrid Work

**Live dashboard:** [https://public.tableau.com/views/Book1_17980930798560/Dashboard1](https://public.tableau.com/views/Book1_17980930798560/Dashboard1)

## Question
How do weekday and hourly patterns of foot traffic in Melbourne's CBD reflect hybrid work, which places are busiest, and is 2026 busier or quieter than 2025?

## Data
- Source: City of Melbourne Open Data, Pedestrian Counting System (counts per hour) and Pedestrian Counting System - Sensor Locations
- Licence / attribution: [check the licence on each dataset page and copy it here]
- Raw file coverage: 24 Dec 2024 to 23 Dec 2026 (1,635,608 hourly rows, 102 sensors with counts)
- Analysis window: 1 Jan 2025 to 30 Nov 2026 (full calendar months only)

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
- **Busiest locations:** The busiest sensors over the window were Flinders La-Swanston St (West), Town Hall (West) and Southbank Promenade. [Add one sentence on where these are and what they have in common.]
- **Weekday mornings:** At 8am, average counts per sensor were about 605-620 on Tuesday to Thursday, but about 500 on Monday and about 450 on Friday. That is roughly 19% lower on Monday and 27% lower on Friday than the Tuesday to Thursday average. Weekend mornings were much quieter, at about 170-190.
- **Evenings:** At 5pm, counts were highest on Thursday (about 1,023) and lowest on Sunday (about 657). Saturday at 5pm (about 840) was almost as busy as Monday at 5pm (about 848), which suggests leisure traffic matters at the weekend, not only commuting.
- **Overall:** Averaged across all 24 hours, Friday and Saturday were the busiest days and Sunday and Monday the quietest, which shows why looking at specific hours tells a different story from one daily average.
- **Weekend leisure spots:** Across the sensors with good coverage, weekends made up 28.4% of all traffic. The sensors with the highest weekend share (35-38%) were all outdoors, and most were near dining, markets, arts venues, the waterfront or the Convention Centre, such as Lygon St (West), Chinatown-Lt Bourke St (South) and QV Market-Peel St. This suggests these places are driven more by leisure and events than by commuting. [Confirm the place types by looking at the sensors on a map.]
- **2026 versus 2025:** Comparing January to November, total traffic at the complete sensors was about 1.4% higher in 2026. The year started stronger (most months up 3-6% on 2025), but August (-2.9%), October (-3.3%) and November (-4.4%) were lower. The data cannot show why.
- **Peak hours:** The 15 highest hourly counts were roughly 7,800 to 11,100 people in a single hour, many times the usual figure for that sensor, weekday and hour. They were surrounded by normal counts, and several appeared at two neighbouring sensors at once, so they look like real crowds at large events, not sensor faults. The same Southbank and Hamer Hall sensors peaked at 9am on a Sunday in both April 2025 and March 2026, which suggests a recurring annual event. [Add the events you could confirm from event listings, and say which spikes remain unexplained.]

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