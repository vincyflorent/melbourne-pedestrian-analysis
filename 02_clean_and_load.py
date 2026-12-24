"""Step 2: clean the Melbourne pedestrian data and load it into SQLite.

Usage (from the project folder):
    python 02_clean_and_load.py

Put these two files in a folder called data/ next to this script:
    data/pedestrian-counting-system-monthly-counts-per-hour.csv
    data/pedestrian-counting-system-sensor-locations.csv

Every cleaning decision is explained in a comment. Change the settings below if
you disagree with a choice, and write your reasoning in your README.
"""
import sqlite3
from pathlib import Path

import pandas as pd

DATA = Path("data")
COUNTS_CSV = DATA / "pedestrian-counting-system-monthly-counts-per-hour.csv"
SENSORS_CSV = DATA / "pedestrian-counting-system-sensor-locations.csv"
DB_PATH = "melbourne_pedestrians.db"

# DECISION 1: the file starts mid-month (24 Dec 2024) and the latest month is
# also incomplete. Comparing part-months with full months would be misleading,
# so the analysis window only covers full calendar months.
WINDOW_START = "2025-01-01"
WINDOW_END = "2026-11-30"

# DECISION 2: a sensor needs data for at least this share of the window's
# hours to count as "complete". Sensors that were installed or removed part way
# through would otherwise make totals look like foot traffic changed.
MIN_COVERAGE = 0.90


def load_counts() -> pd.DataFrame:
    df = pd.read_csv(COUNTS_CSV)

    # sensing_date is text such as "2026-12-23"; hourday is 0-23.
    df["sensing_date"] = pd.to_datetime(df["sensing_date"], utc=True).dt.tz_localize(None)
    df["timestamp"] = df["sensing_date"] + pd.to_timedelta(df["hourday"], unit="h")

    # Convenience columns for grouping later.
    df["year"] = df["sensing_date"].dt.year
    df["month"] = df["sensing_date"].dt.month
    df["day_of_week"] = df["sensing_date"].dt.day_name()
    df["is_weekend"] = df["sensing_date"].dt.dayofweek >= 5

    # DECISION 3: sensor_name and location are blank for two locations that
    # are not in the sensor file. Names are also not unique (two sensors can
    # share one), so location_id is used as the key everywhere instead.
    df = df.drop(columns=["id", "sensor_name", "location"])
    return df


def load_sensors() -> pd.DataFrame:
    s = pd.read_csv(SENSORS_CSV)
    s = s[["location_id", "sensor_description", "location_type", "latitude", "longitude",
           "installation_date", "note"]].copy()
    s["installation_date"] = pd.to_datetime(s["installation_date"], errors="coerce")
    # The note column holds "<Null>" in places; make it a real missing value.
    s["note"] = s["note"].replace("<Null>", pd.NA)
    return s


def main() -> None:
    counts = load_counts()
    sensors = load_sensors()

    # Quality checks worth reporting in your README.
    print("Rows loaded:", len(counts))
    print("Duplicate location/date/hour rows:",
          counts.duplicated(["location_id", "sensing_date", "hourday"]).sum())
    not_in_sensors = sorted(set(counts["location_id"]) - set(sensors["location_id"]))
    print("Locations with counts but no sensor details:", not_in_sensors)

    # Keep full months only.
    in_window = counts["sensing_date"].between(WINDOW_START, WINDOW_END)
    counts = counts[in_window].copy()
    print("Rows inside analysis window:", len(counts))

    # Flag sensors with enough coverage across the whole window.
    hours_in_window = (pd.Timestamp(WINDOW_END) - pd.Timestamp(WINDOW_START)).days * 24 + 24
    coverage = counts.groupby("location_id").size() / hours_in_window
    complete = coverage[coverage >= MIN_COVERAGE].index
    counts["complete_sensor"] = counts["location_id"].isin(complete)
    print(f"Sensors meeting {MIN_COVERAGE:.0%} coverage:", len(complete),
          "of", counts["location_id"].nunique())

    with sqlite3.connect(DB_PATH) as con:
        counts.to_sql("counts", con, if_exists="replace", index=False)
        sensors.to_sql("sensors", con, if_exists="replace", index=False)
        con.execute("CREATE INDEX IF NOT EXISTS idx_counts_loc ON counts(location_id)")
        con.execute("CREATE INDEX IF NOT EXISTS idx_counts_date ON counts(sensing_date)")
    print("Saved", DB_PATH)


if __name__ == "__main__":
    main()
