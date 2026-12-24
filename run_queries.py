import sqlite3
import pandas as pd

pd.set_option("display.width", 200)
pd.set_option("display.max_columns", None)

con = sqlite3.connect("melbourne_pedestrians.db")

query = """
WITH top_hours AS (
    SELECT location_id, sensing_date, day_of_week, hourday, pedestriancount
    FROM counts
    ORDER BY pedestriancount DESC
    LIMIT 15
)
SELECT SUBSTR(h.sensing_date, 1, 10) AS date,
       h.day_of_week,
       h.hourday,
       h.location_id,
       COALESCE(s.sensor_description, 'Unknown') AS place,
       h.pedestriancount,
       (SELECT ROUND(AVG(c.pedestriancount), 0)
        FROM counts c
        WHERE c.location_id = h.location_id
          AND c.day_of_week = h.day_of_week
          AND c.hourday = h.hourday) AS typical_count
FROM top_hours h
LEFT JOIN sensors s ON s.location_id = h.location_id
ORDER BY h.pedestriancount DESC;
"""

print(pd.read_sql(query, con))