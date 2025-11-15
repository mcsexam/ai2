import calendar

def generate_month_calendar():
    try:
        year = int(input("Enter the year (e.g., 2024): "))
        month = int(input("Enter the month (1-12): "))

        if not (1 <= month <= 12):
            print("Invalid month! Please enter a number between 1 and 12.")
            return

        print(f"\nCalendar for {calendar.month_name[month]} {year}:\n")
        print(calendar.month(year, month))

    except ValueError:
        print("Invalid input! Please enter valid numeric values for year and month.")

if __name__ == "__main__":
    generate_month_calendar()
