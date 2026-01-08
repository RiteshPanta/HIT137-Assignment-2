import os
import glob
import csv
import math


# ---------- Helpers ----------
MONTHS = [
    "January", "February", "March", "April", "May", "June",
    "July", "August", "September", "October", "November", "December"
]

def month_to_season_aus(month_name: str) -> str:
    # Australian seasons:
    # Summer: Dec-Feb, Autumn: Mar-May, Winter: Jun-Aug, Spring: Sep-Nov
    if month_name in ("December", "January", "February"):
        return "Summer"
    if month_name in ("March", "April", "May"):
        return "Autumn"
    if month_name in ("June", "July", "August"):
        return "Winter"
    return "Spring"


def to_float_or_none(value):
    """
    Converts a string to float.
    Returns None if value is empty, NaN, or not a number.
    """
    if value is None:
        return None
    s = str(value).strip()
    if s == "" or s.lower() == "nan":
        return None
    try:
        return float(s)
    except ValueError:
        return None


def mean(values):
    return sum(values) / len(values) if values else None


def std_dev(values):
    """
    Population standard deviation (simple + common for assignments):
    sqrt( average( (x - mean)^2 ) )
    """
    if not values:
        return None
    m = mean(values)
    var = sum((x - m) ** 2 for x in values) / len(values)
    return math.sqrt(var)


# ---------- Main Processing ----------
def main():
    # Always find temperatures folder next to this script
    base_dir = os.path.dirname(os.path.abspath(__file__))
    temp_dir = os.path.join(base_dir, "temperatures")

    csv_files = sorted(glob.glob(os.path.join(temp_dir, "*.csv")))
    if not csv_files:
        print("No CSV files found inside 'temperatures' folder.")
        return

    # Seasonal totals across ALL stations & years
    season_sum = {"Summer": 0.0, "Autumn": 0.0, "Winter": 0.0, "Spring": 0.0}
    season_count = {"Summer": 0, "Autumn": 0, "Winter": 0, "Spring": 0}

    # Station stats across ALL years/files
    station_min = {}      # station -> min temp
    station_max = {}      # station -> max temp
    station_values = {}   # station -> list of all temps (for std dev)

    for file_path in csv_files:
        with open(file_path, "r", encoding="utf-8-sig") as f:
            reader = csv.DictReader(f)

            # Check required columns exist
            required = ["STATION_NAME"] + MONTHS
            for col in required:
                if col not in reader.fieldnames:
                    raise ValueError(
                        f"Missing column '{col}' in file {os.path.basename(file_path)}.\n"
                        f"Found columns: {reader.fieldnames}"
                    )

            for row in reader:
                station = row["STATION_NAME"].strip()

                # Ensure station lists exist
                if station not in station_values:
                    station_values[station] = []

                for month in MONTHS:
                    temp = to_float_or_none(row.get(month))
                    if temp is None:
                        continue  # ignore missing/NaN

                    # --- Seasonal stats (ALL stations, ALL years) ---
                    season = month_to_season_aus(month)
                    season_sum[season] += temp
                    season_count[season] += 1

                    # --- Station min/max ---
                    if station not in station_min or temp < station_min[station]:
                        station_min[station] = temp
                    if station not in station_max or temp > station_max[station]:
                        station_max[station] = temp

                    # --- For standard deviation ---
                    station_values[station].append(temp)

    # ---------- 1) Seasonal Average ----------
    with open("average_temp.txt", "w", encoding="utf-8") as out:
        for season in ["Summer", "Autumn", "Winter", "Spring"]:
            if season_count[season] == 0:
                out.write(f"{season}: No data\n")
            else:
                avg = season_sum[season] / season_count[season]
                out.write(f"{season}: {avg:.1f}°C\n")

    # ---------- 2) Largest Temperature Range ----------
    station_range = {}
    for st in station_min:
        if st in station_max:
            station_range[st] = station_max[st] - station_min[st]

    if station_range:
        max_range = max(station_range.values())
        winners = [st for st, r in station_range.items() if abs(r - max_range) < 1e-9]
    else:
        max_range = None
        winners = []

    with open("largest_temp_range_station.txt", "w", encoding="utf-8") as out:
        if not winners:
            out.write("No station temperature data found.\n")
        else:
            for st in sorted(winners):
                r = station_range[st]
                out.write(
                    f"{st}: Range {r:.1f}°C (Max: {station_max[st]:.1f}°C, Min: {station_min[st]:.1f}°C)\n"
                )

    # ---------- 3) Temperature Stability (Std Dev) ----------
    station_std = {}
    for st, vals in station_values.items():
        sd = std_dev(vals)
        if sd is not None:
            station_std[st] = sd

    with open("temperature_stability_stations.txt", "w", encoding="utf-8") as out:
        if not station_std:
            out.write("No station temperature data found.\n")
        else:
            min_sd = min(station_std.values())
            max_sd = max(station_std.values())

            most_stable = [st for st, sd in station_std.items() if abs(sd - min_sd) < 1e-9]
            most_variable = [st for st, sd in station_std.items() if abs(sd - max_sd) < 1e-9]

            for st in sorted(most_stable):
                out.write(f"Most Stable: {st}: StdDev {station_std[st]:.1f}°C\n")
            for st in sorted(most_variable):
                out.write(f"Most Variable: {st}: StdDev {station_std[st]:.1f}°C\n")

    print("✅ Done! Created:")
    print(" - average_temp.txt")
    print(" - largest_temp_range_station.txt")
    print(" - temperature_stability_stations.txt")


if __name__ == "__main__":
    main()
