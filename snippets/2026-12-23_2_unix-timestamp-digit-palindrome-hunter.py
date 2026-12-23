# Title: Unix Timestamp Digit Palindrome Hunter

# Finds the next Unix timestamp that is a palindrome when its digits are reversed.
# Interesting because Unix timestamps are constantly ticking forward, and palindromic
# timestamps are surprisingly rare—this shows how "special" moments in computer time actually are.

import time

def is_palindrome(n):
    s = str(n)
    return s == s[::-1]

def find_next_palindrome_timestamp(start_ts):
    ts = start_ts
    while True:
        if is_palindrome(ts):
            return ts
        ts += 1
        if ts > start_ts + 10_000_000:
            return None

now = int(time.time())
print(f"Current Unix timestamp: {now}")
print(f"Is it a palindrome? {is_palindrome(now)}\n")

print("Searching for the next palindromic Unix timestamp...")
next_palin = find_next_palindrome_timestamp(now)

if next_palin:
    seconds_away = next_palin - now
    days_away = seconds_away / 86400
    
    from datetime import datetime
    future_date = datetime.fromtimestamp(next_palin)
    
    print(f"Found: {next_palin}")
    print(f"Date: {future_date}")
    print(f"That's {seconds_away:,} seconds ({days_away:.1f} days) away!")
else:
    print("No palindrome found in the next 10 million seconds.")

print("\n--- Palindromic timestamps in the past ---")
palin_count = 0
ts = now - 10_000_000
while ts < now and palin_count < 5:
    if is_palindrome(ts):
        past_date = datetime.fromtimestamp(ts)
        print(f"{ts} → {past_date}")
        palin_count += 1
    ts += 1
