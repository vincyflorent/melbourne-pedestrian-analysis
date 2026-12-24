import sqlite3
import pandas as pd

con = sqlite3.connect("melbourne_pedestrians.db")

# 1. Average count by day of week and hour (complete sensors)
pd.read_sql("""
    SELECT day_of_week, hourday, ROUND(AVG(pedestriancount), 1) AS avg_count
    FROM counts
    WHERE complete_sensor = 1
    GROUP BY day_of_week, hourday
""", con).to_csv("tableau_hourly_pattern.csv", index=False)

# 2. One row per sensor: location, average count, weekend share
pd.read_sql("""
    SELECT c.location_id,
           s.sensor_description AS place,
           s.location_type,
           s.latitude,
           s.longitude,
           ROUND(AVG(c.pedestriancount), 1) AS avg_hourly_count,
           ROUND(100.0 * SUM(CASE WHEN c.is_weekend = 1 THEN c.pedestriancount END)
                 / SUM(c.pedestriancount), 1) AS weekend_share_pct
    FROM counts c
    JOIN sensors s ON s.location_id = c.location_id
    WHERE c.complete_sensor = 1
    GROUP BY c.location_id, place, s.location_type, s.latitude, s.longitude
""", con).to_csv("tableau_sensors.csv", index=False)

# 3. Monthly totals for 2025 and 2026 (Jan to Nov)
pd.read_sql("""
    SELECT year, month, SUM(pedestriancount) AS total_count
    FROM counts
    WHERE complete_sensor = 1 AND month <= 11
    GROUP BY year, month
    ORDER BY year, month
""", con).to_csv("tableau_monthly.csv", index=False)

print("Wrote tableau_hourly_pattern.csv, tableau_sensors.csv, tableau_monthly.csv")
