#user input
userInput = int(input("ENTER YOUR NUMBER OF HOURS : "))

def convert_to_hours(n):
    hours_to_minutes = n*60
    return hours_to_minutes*60

print(f"{convert_to_hours(userInput)} s")