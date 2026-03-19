# CLI interface for Weather Tracker
from .api import WeatherAPI
from .db import WeatherDB
from .export import export_csv

DB_FILE = "weather_history.db"


def main():
    api = WeatherAPI()
    db = WeatherDB(DB_FILE)

    while True:
        print("\n=== Weather Tracker ===")
        print("1. Check weather")
        print("2. View history")
        print("3. Export to CSV")
        print("4. Quit")

        choice = input("\nChoice: ")

        if choice == "1":
            check_weather(api, db)
        elif choice == "2":
            view_history(db)
        elif choice == "3":
            export_data(db)
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice")


def check_weather(api, db):
    city = input("City: ").strip()
    if not city:
        print("No city entered")
        return
    try:
        record = api.get_current(city)
        print(f"\n{record}")
        db.save(record)
        print("Saved to database.")
    except ConnectionError:
        print("No internet.")
    except ValueError as e:
        print(f"Error: {e}")


def view_history(db):
    query = input(
        "City (or 'all'): "
    ).strip()
    city = (
        None if query == "all"
        else query
    )
    records = db.get_history(city)
    if not records:
        print("No records found.")
        return
    for r in records:
        print(
            f"  {r.timestamp}  "
            f"{r.city:<10}"
            f"{r.temp_c:>3}°C  "
            f"{r.condition}"
        )


def export_data(db):
    records = db.get_history()
    if not records:
        print("No data to export.")
        return
    path = "weather_export.csv"
    count = export_csv(
        records, path
    )
    print(
        f"Exported {count} records "
        f"to {path}"
    )


if __name__ == "__main__":
    main()
