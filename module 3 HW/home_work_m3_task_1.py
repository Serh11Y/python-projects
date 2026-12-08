
# we are importing necessary module
from datetime import datetime

# This function calculates the number of days from the input date to today
def get_days_from_today(input_date):
        datetime_object = datetime.strptime(input_date, '%Y-%m-%d')
        today = datetime.today()
        delta = today - datetime_object
        return int(delta.days)

# Main program loop
input_date = input("Enter a date in YYYY-MM-DD format: ")

# The program will continue to prompt the user for dates until they type 'exit'
while input_date != "exit":
    try:
        days_difference = get_days_from_today(input_date)
        print(f"The number of days from {input_date} to today is: {days_difference} days.")
    except ValueError:
        print("Invalid date format. Please use YYYY-MM-DD.")
    input_date = input("Enter a date in YYYY-MM-DD format (or 'exit' to quit): ")

# final message to the user when they exit the program  
print("Exiting the program. Thank you for using the date calculator! Bye!")