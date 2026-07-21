# TUPLE (tuple)

db_connection = ("prod-db.internal", 5432)
http_response = (200, "OK")
server_location = ("Mumbai", 19.0760, 72.8777)

print(f"Database Connection : {db_connection}")
print(f"HTTP Response       : {http_response}")
print(f"Server Location     : {server_location}")

# Tuples are IMMUTABLE - "list" that can never be modified after creation.
# Uncomment the next line to see the error this causes:
# db_connection[0] = "new-host"   # TypeError: 'tuple' object does not support item assignment

# ---------------------------------------------------------------
# Unpacking - tuple's superpower
# ---------------------------------------------------------------

host, port = db_connection
print(f"Host                : {host}")
print(f"Port                : {port}")

status_code, message = http_response
print(f"Status Code         : {status_code}")
print(f"Message             : {message}")


# ---------------------------------------------------------------
# List vs Tuple - the rule
# ---------------------------------------------------------------
# Data that SHOULD change       -> list
# Data that should NEVER change -> tuple

# can be used as dictionary keys.
location_cache = {
    server_location: "Primary data center"
}

print(f"Location Cache      : {location_cache}")
print(f"Lookup Result       : {location_cache[server_location]}")