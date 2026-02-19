
# Python program to display calendar of the given month and year

# importing calendar module
import calendar

# take input from user
yy = int(input("Enter year: "))
mm = int(input("Enter month: "))

# display the calendar
print(calendar.month(yy, mm))
