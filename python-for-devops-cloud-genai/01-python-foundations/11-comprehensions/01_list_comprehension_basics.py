# ============================================================
# Python List Comprehensions
# Multiple Real-World Examples
# ============================================================

# ============================================================
# Currency Conversion (USD → INR)
# ============================================================

print("========== Currency Conversion ==========\n")

prices_usd = [10, 25, 40, 55, 70]
exchange_rate = 90

# Normal way
prices_inr = []

for price in prices_usd:
    prices_inr.append(price * exchange_rate)

print("Using for loop:")
print(prices_inr)

# List comprehension
prices_inr = [price * exchange_rate for price in prices_usd]

print("\nUsing list comprehension:")
print(prices_inr)


print("\n" + "=" * 60 + "\n")


# ============================================================
# Celsius to Fahrenheit
# ============================================================

print("========== Temperature Conversion ==========\n")

temperatures_c = [20, 25, 30, 35]

# Normal way
temperatures_f = []

for temp in temperatures_c:
    temperatures_f.append((temp * 9 / 5) + 32)

print("Using for loop:")
print(temperatures_f)

# List comprehension
temperatures_f = [(temp * 9 / 5) + 32 for temp in temperatures_c]

print("\nUsing list comprehension:")
print(temperatures_f)


print("\n" + "=" * 60 + "\n")


# ============================================================
# Add 18% GST
# ============================================================

print("========== GST Calculation ==========\n")

prices = [500, 1200, 850, 1500]

# Normal way
final_prices = []

for price in prices:
    final_prices.append(price * 1.18)

print("Using for loop:")
print(final_prices)

# List comprehension
final_prices = [price * 1.18 for price in prices]

print("\nUsing list comprehension:")
print(final_prices)


print("\n" + "=" * 60 + "\n")

# ============================================================
# Generate Server URLs (DevOps Example)
# ============================================================

print("========== Generate Server URLs ==========\n")

servers = ["web-01", "web-02", "db-01", "cache-01"]

# Normal way
urls = []

for server in servers:
    urls.append(f"https://{server}.company.com")

print("Using for loop:")
print(urls)

# List comprehension
urls = [f"https://{server}.company.com" for server in servers]

print("\nUsing list comprehension:")
print(urls)

print("\n" + "=" * 60)
print("All examples completed!")
print("=" * 60)

# String Transformation
# Real-world scenario: normalizing cloud region codes for a config file

regions = ["ap-south-1", "us-east-1", "eu-west-1"]

upper_regions = [region.upper() for region in regions]

print(upper_regions)
# Output: ['AP-SOUTH-1', 'US-EAST-1', 'EU-WEST-1']


# Another common DevOps use case — stripping whitespace from env variable names
raw_env_keys = [" API_KEY ", "DB_HOST  ", "  REDIS_PORT"]

clean_env_keys = [key.strip() for key in raw_env_keys]

print(clean_env_keys)
# Output: ['API_KEY', 'DB_HOST', 'REDIS_PORT']
