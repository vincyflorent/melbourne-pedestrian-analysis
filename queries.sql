-- Step 3: SQL queries for the Melbourne pedestrian project.
-- Run these in VS Code with the "SQLite Viewer"/"SQLite" extension, or in DB Browser for SQLite.
-- Tables: counts (one row per sensor per hour) and sensors (one row per sensor).
-- Use complete_sensor = 1 so that sensors installed or removed part way through
-- do not distort comparisons.

-- WORKED EXAMPLE 1: average hourly count per sensor, by day of week.
SELECT day_of_week,
       ROUND(AVG(pedestriancount), 1) AS avg_count_per_sensor_hour
FROM counts
WHERE complete_sensor = 1
GROUP BY day_of_week
ORDER BY avg_count_per_sensor_hour DESC;

-- WORKED EXAMPLE 2: the five busiest sensors (total count over the window).
SELECT c.location_id,
       COALESCE(s.sensor_description, 'Unknown (not in sensor file)') AS place,
       SUM(c.pedestriancount) AS total_count
FROM counts c
LEFT JOIN sensors s ON s.location_id = c.location_id
WHERE c.complete_sensor = 1
GROUP BY c.location_id, place
ORDER BY total_count DESC
LIMIT 5;

-- YOUR TURN (write these yourself, then check the results make sense):
-- Q3. For each day of week, what is the average count at 8am (hourday = 8)
--     compared with 5pm (hourday = 17)? What does that say about commuting?
-- Q4. Which 10 sensors have the biggest share of their traffic on weekends?
--     (hint: is_weekend, SUM, and a ratio)
-- Q5. How does total traffic in each month of 2026 compare with the same month
--     of 2025? (hint: GROUP BY month, year; then compare in Python or Tableau)
-- Q6. Which single hours had the highest counts, and where? Look them up
--     (events?) and decide if they are real or sensor errors.
