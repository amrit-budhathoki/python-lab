# Title: The Century Leap Year Anomaly

# Discovers the quirk where most century years aren't leap years, but some are!
# This oddity trips up many calendar systems: 1900 wasn't a leap year, but 2000 was.
# The rule: divisible by 400 = leap year, otherwise divisible by 100 = NOT a leap year.

from datetime import date, timedelta

def is_leap_year(year):
    """Check if a year is a leap year using the Gregorian calendar rules."""
    if year % 400 == 0:
        return True
    if year % 100 == 0:
        return False
    if year % 4 == 0:
        return True
    return False

def days_in_february(year):
    """Return the number of days in February for a given year."""
    return 29 if is_leap_year(year) else 28

print("🗓️  CENTURY LEAP YEAR ANOMALY 🗓️\n")
print("Why do century years break the leap year rule?\n")

# Check all century years from 1600 to 2400
century_years = [y for y in range(1600, 2401, 100)]

leap_centuries = []
non_leap_centuries = []

for year in century_years:
    if is_leap_year(year):
        leap_centuries.append(year)
    else:
        non_leap_centuries.append(year)

print(f"📅 Leap century years (divisible by 400):")
print(f"   {', '.join(map(str, leap_centuries))}\n")

print(f"❌ Non-leap century years (divisible by 100, not 400):")
print(f"   {', '.join(map(str, non_leap_centuries))}\n")

# Show the anomaly: compare 1900 vs 2000
print("🤔 THE ANOMALY IN ACTION:\n")
print("   Year 1900: Divisible by 100 ✓, but NOT by 400 ✗")
print(f"   → February has {days_in_february(1900)} days (NOT a leap year!)\n")

print("   Year 2000: Divisible by 100 ✓, AND by 400 ✓")
print(f"   → February has {days_in_february(2000)} days (IS a leap year!)\n")

# Show the pattern
print("💡 THE RULE:")
print("   • Every 4 years → leap year")
print("   • EXCEPT every 100 years → NOT a leap year")
print("   • EXCEPT every 400 years → IS a leap year\n")

# Calculate how many extra days we "gained" or "lost"
leap_count = len(leap_centuries)
non_leap_count = len(non_leap_centuries)
extra_days = leap_count - non_leap_count

print(f"📊 STATISTICS (1600-2400):")
print(f"   Leap centuries: {leap_count}")
print(f"   Non-leap centuries: {non_leap_count}")
print(f"   Net leap days gained: {extra_days * 29}")
