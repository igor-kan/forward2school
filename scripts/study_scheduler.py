from datetime import date, timedelta


def schedule(start: date, intervals=(1, 3, 7, 16, 35)):
    return [start + timedelta(days=d) for d in intervals]


if __name__ == "__main__":
    start = date(2026, 1, 31)
    print("Spaced-review dates for material first studied on", start.isoformat())
    for i, d in enumerate(schedule(start), 1):
        print(f"  review {i}: {d.isoformat()}")
