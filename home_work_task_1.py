from datetime import datetime

def get_days_from_today(input_date):
        datetime_object = datetime.strptime(input_date, '%Y-%m-%d')
        today = datetime.today()
        delta = today - datetime_object
        return delta.days

input_date = input("Enter a date in YYYY-MM-DD format: ")

while input_date != "exit":
    try:
        days_difference = get_days_from_today(input_date)
        print(f"The number of days from {input_date} to today is: {days_difference} days.")
    except ValueError:
        print("Invalid date format. Please use YYYY-MM-DD.")
    input_date = input("Enter a date in YYYY-MM-DD format (or 'exit' to quit): ")

print("Exiting the program. Thank you for using the date calculator! Bye!")