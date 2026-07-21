days_since_last_booking = 30
minimum_gap_required = 21

is_eligible = days_since_last_booking >= minimum_gap_required
print(f"Days Since Last Booking : {days_since_last_booking}")
print(f"Minimum Gap Required    : {minimum_gap_required}")
print(f"Is Eligible?            : {is_eligible}")

entered_pin = "9182"
saved_pin = "9182"

print(f"Entered PIN             : {entered_pin}")
print(f"Saved PIN               : {saved_pin}")
print(f"PINs Match?             : {entered_pin == saved_pin}")
print(f"PINs Are Different?     : {entered_pin != saved_pin}")

city1 = "Delhi"
city2 = "delhi"

print(f"City 1                  : {city1}")
print(f"City 2                  : {city2}")
print(f"Are both cities equal?  : {city1 == city2}")   # False (case-sensitive)

current_temp = 42
safe_limit = 38

print(f"Current Temperature     : {current_temp}°C")
print(f"Safe Temperature Limit  : {safe_limit}°C")
print(f"Temperature > Limit?    : {current_temp > safe_limit}")
print(f"Temperature < Limit?    : {current_temp < safe_limit}")

# Greater than or equal to (>=) and Less than or equal to (<=)

wallet_balance = 500
order_amount = 500

can_place_order = wallet_balance >= order_amount

print(f"Wallet Balance          : ₹{wallet_balance}")
print(f"Order Amount            : ₹{order_amount}")
print(f"Can Place Order?        : {can_place_order}")