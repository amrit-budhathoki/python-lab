# Title: Leap Year Paradox Explorer

# Discovers the curious pattern of leap years: most people think they occur
# every 4 years, but the century rule (divisible by 400) creates surprising gaps.
# This visualizes the "missing" leap years across 2000 years and finds the longest droughts.

from datetime import datetime, timedelta

def is_leap(year):
    return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)

def find_leap_droughts(start_year, end_year):
    """Find the longest gaps between leap years"""
    leap_years = [y for y in range(start_year, end_year) if is_leap(y)]
    
    droughts = []
    for i in range(len(leap_years) - 1):
        gap = leap_years[i + 1] - leap_years[i]
        droughts.append((gap, leap_years[i], leap_years[i + 1]))
    
    return sorted(droughts, reverse=True)[:5]

def visualize_century(century_start):
    """Show leap years in a century with ASCII art"""
    years = range(century_start, century_start + 100)
    leap_count = sum(1 for y in years if is_leap(y))
    
    visual = ""
    for i, year in enumerate(years):
        if i % 20 == 0:
            visual += "\n"
        visual += "█" if is_leap(year) else "·"
    
    return visual, leap_count

print("=" * 60)
print("LEAP YEAR PARADOX EXPLORER")
print("=" * 60)

print("\n📅 Leap Year Distribution (2000-2399):")
print("   █ = Leap year  |  · = Common year\n")

for century in range(2000, 2400, 100):
    visual, count = visualize_century(century)
    print(f"{century}s ({count} leap years):{visual}")

print("\n\n⏳ Longest Droughts Between Leap Years (2000-3000):")
print("-" * 60)
droughts = find_leap_droughts(2000, 3000)

for rank, (gap, year1, year2) in enumerate(droughts, 1):
    gap_desc = "years" if gap > 1 else "year"
    print(f"{rank}. {gap} {gap_desc}: {year1} → {year2}")
    
    # Show which years were skipped
    skipped = [y for y in range(year1 + 1, year2) if y % 100 == 0 and y % 400 != 0]
    if skipped:
        print(f"   (Century rule skipped: {skipped})")

print("\n🔍 Why This Matters:")
print("   • Leap years keep our calendar aligned with Earth's orbit")
print("   • The 4-year rule creates a slight overshoot")
print("   • The 100-year rule corrects it (too much!)")
print("   • The 400-year rule fine-tunes back")
print("   • Result: beautifully chaotic patterns!")

print("\n" + "=" * 60)
