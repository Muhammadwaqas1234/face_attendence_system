import csv
import os
from datetime import datetime

FILE = "data/attendance.csv"
HEADERS = ["Name", "Date", "Entry Time", "Exit Time", "Total Time"]

def ensure_file():
    os.makedirs("data", exist_ok=True)
    if not os.path.exists(FILE):
        with open(FILE, "w", newline="") as f:
            csv.writer(f).writerow(HEADERS)

def read_rows():
    ensure_file()
    with open(FILE, newline="") as f:
        return list(csv.DictReader(f))

def write_rows(rows):
    with open(FILE, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=HEADERS)
        writer.writeheader()
        writer.writerows(rows)

def today():
    return datetime.now().strftime("%Y-%m-%d")

def now():
    return datetime.now().strftime("%H:%M:%S")

def mark_entry(name):
    rows = read_rows()

    for row in rows:
        if row["Name"] == name and row["Date"] == today():
            return {"message": f"Entry already recorded at {row['Entry Time']}"}

    rows.append({
        "Name": name,
        "Date": today(),
        "Entry Time": now(),
        "Exit Time": "",
        "Total Time": ""
    })

    write_rows(rows)
    return {"message": f"Entry recorded at {now()}"}

def mark_exit(name):
    rows = read_rows()
    exit_time = datetime.now()

    for row in rows:
        if row["Name"] == name and row["Date"] == today():
            if not row["Entry Time"]:
                return {"message": "Entry time not found"}

            if row["Exit Time"]:
                return {"message": f"Exit already recorded at {row['Exit Time']}"}

            entry_dt = datetime.strptime(
                f"{row['Date']} {row['Entry Time']}",
                "%Y-%m-%d %H:%M:%S"
            )

            diff = exit_time - entry_dt
            hours = diff.seconds // 3600
            minutes = (diff.seconds % 3600) // 60

            row["Exit Time"] = exit_time.strftime("%H:%M:%S")
            row["Total Time"] = f"{hours:02d}:{minutes:02d}"

            write_rows(rows)
            return {"message": f"Exit recorded. Total time {row['Total Time']}"}

    return {"message": "Entry time not found"}
