# Python's built in tools for dates
from datetime import datetime, date, timedelta


# Function: Validate period start date
def validate_date(period_start):
    # Try to convert the user's text into a date
    try:
        # Convert string into a date using YYYY-MM-DD format
        start_date = datetime.strptime(period_start, "%Y-%m-%d").date()

        # Check if the entered date is in the future
        if start_date > date.today():

            # Raise an error: Past period can't start in the future
            raise ValueError("Period start date cannot be in the future")
        
        # Return the valid date
        return start_date
        
    # Catch errors caused by an invalid date or format
    except ValueError:
        # Check whether the date could be converted successfully or (if unsuccessful) tell the user to enter a valid date
        raise ValueError("Please enter a valid period start date that does not take place in the future")
    
# Function: Validate cycle length
def validate_cycleLength(cycle_length):
    # Try to convert user's input into whole number
    try:
        cycle_length = int(cycle_length)

    except:
        # Error message if cycle length is not a whole number
        raise ValueError("Cycle length must be a whole numeric number")
    
    if cycle_length <= 0:
        # Reject the invalid cycle length
        raise ValueError("Cycle length must be greater than zero")
    
    return cycle_length

# Function: Predict next period (perform calculation)
def predict_nextPeriod(period_start, cycle_length):
    # Validate start date and cycle length
    start_date = validate_date(period_start)
    cycle_length = validate_cycleLength(cycle_length)

    # calculate next period
    next_period = start_date + timedelta(days = cycle_length)
    return next_period

# Function: Collect user input
def collect_userInput():
    while True:
        # Ask the user for the most recent period start date
        period_start = input("Please enter your most recent period start date (YYYY-MM-DD): ")
        cycle_length = input("Please enter your cycle length in days: ")

        try: 
            # Calculate next period
            next_period = predict_nextPeriod(period_start, cycle_length)
            return next_period
        
        # catch validation errors
        except ValueError as error:
            # Display error
            print("Error: ", error)
            print("Please re-enter values")

if __name__ == "__main__":
    print("===== Welcome to the Period Pros Period Tracker =====")
    result = collect_userInput()
    print("Estimated next period:", result)
    print("Note: Actual period dates may vary")