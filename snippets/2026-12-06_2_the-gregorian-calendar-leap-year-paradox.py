# Title: The Gregorian Calendar Leap Year Paradox

# Explores the quirky pattern of leap years: why century years need divisibility by 400,
# and visualizes how this creates an odd 400-year cycle. See the surprising rhythm of
# when leap years bunch together and when they mysteriously disappear!

from datetime import date, timedelta

def is_leap(year):
    """Gregorian calendar leap year rule"""
    if year % 400 == 0:
        return True
    if year % 100 == 0:
        return False
    if year % 4 == 0:
        return True
    return False

def count_leap_years(start, end):
    """Count leap years in range"""
    return sum(1 for y in range(start, end) if is_leap(y))

def visualize_leap_cycle(start_year, num_years):
    """Show leap year pattern as ASCII visualization"""
    leap_counts = []
    years_in_decades = []
    
    for decade_start in range(start_year, start_year + num_years, 10):
        leaps = sum(1 for y in range(decade_start, decade_start + 10) if is_leap(y))
        leap_counts.append(leaps)
        years_in_decades.append(f"{decade_start}s")
    
    max_height = max(leap_counts)
    print("Leap Years Per Decade (1800-2200):")
    print()
    
    for height in range(max_height, 0, -1):
        for count in leap_counts:
            if count >= height:
                print("  █ ", end="")
            else:
                print("    ", end="")
        print()
    
    for label in years_in_decades:
        print(f" {label}", end="")
    print("\n")

def find_leap_year_anomalies(start, end):
    """Find unusual leap year patterns"""
    print(f"Leap Year Anomalies ({start}-{end}):")
    print()
    
    # Find longest gap without leap year
    max_gap = 0
    gap_start = start
    last_leap = start if is_leap(start) else start + 1
    
    for year in range(start, end):
        if is_leap(year):
            gap = year - last_leap
            if gap > max_gap:
                max_gap = gap
                gap_start = last_leap
            last_leap = year
    
    print(f"  Longest gap between leap years: {max_gap} years")
    print(f"  Occurs around: {gap_start}-{gap_start + max_gap}")
    
    # Century year rule violations
    print(f"\n  Century years in range:")
    for year in range(((start // 100) + 1) * 100, end, 100):
        status = "LEAP ✓" if is_leap(year) else "NOT leap ✗"
        print(f"    {year}: {status}")
    
    # Statistics
    total_leap = count_leap_years(start, end)
    total_years = end - start
    expected = total_years * 97 / 400  # ~97 leap years per 400 years
    print(f"\n  Leap years found: {total_leap} (expected ~{expected:.0f})")

# Run analysis
print("=" * 50)
print("GREGORIAN CALENDAR LEAP YEAR ODDITIES")
print("=" * 50)
print()

visualize_leap_cycle(1800, 400)

find_leap_year_anomalies(1800, 2200)

print("\nFunny fact: The year 2000 was a leap year (divisible by 400),")
print("but 1900 and 2100 were NOT (divisible by 100 but not 400)!")
print("=" * 50)
