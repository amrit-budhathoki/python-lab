# Title: Doomsday Algorithm Day Calculator

# This implements Conway's Doomsday Algorithm to find what day of the week
# any date falls on, using only mental math tricks. It's interesting because
# it shows how calendar math has beautiful patterns that let you calculate
# days in your head without looking anything up.

from datetime import datetime

def doomsday(month, day, year):
    """Calculate day of week using Conway's Doomsday Algorithm"""
    
    # Find the century's anchor day
    century = year // 100
    anchor = (5 * (century % 4) + 2) % 7
    
    # Find the year's doomsday
    yr = year % 100
    doomsday_offset = (yr + yr // 4 + anchor) % 7
    
    # Doomsday dates that are easy to remember
    doomsdays = {
        1: 3,   # Jan 3 (or 4 in leap years)
        2: 28,  # Feb 28 (or 29 in leap years)
        3: 7,   # Mar 7
        4: 4,   # Apr 4
        5: 9,   # May 9
        6: 6,   # Jun 6
        7: 11,  # Jul 11
        8: 8,   # Aug 8
        9: 5,   # Sep 5
        10: 10, # Oct 10
        11: 7,  # Nov 7
        12: 12  # Dec 12
    }
    
    # Adjust for leap year in January/February
    is_leap = (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)
    if month == 1 and is_leap:
        doomsday_date = 4
    elif month == 2 and is_leap:
        doomsday_date = 29
    else:
        doomsday_date = doomsdays[month]
    
    # Calculate difference from doomsday
    diff = (day - doomsday_date) % 7
    
    # Combine to get day of week (0=Sunday, 1=Monday, etc.)
    day_of_week = (doomsday_offset + diff) % 7
    
    return day_of_week

# Test on some interesting dates
days = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]

test_dates = [
    (1, 1, 2000, "Y2K"),
    (7, 20, 1969, "Moon Landing"),
    (12, 25, 1642, "Newton born"),
    (2, 29, 2024, "Leap Day"),
    (10, 31, 1517, "Reformation"),
]

print("Conway's Doomsday Algorithm - Verifying with actual calendar:\n")
for month, day, year, event in test_dates:
    calculated = days[doomsday(month, day, year)]
    actual = datetime(year, month, day).strftime("%A")
    match = "✓" if calculated == actual else "✗"
    print(f"{match} {event:20} ({month}/{day}/{year}): {calculated:9} (actual: {actual})")
