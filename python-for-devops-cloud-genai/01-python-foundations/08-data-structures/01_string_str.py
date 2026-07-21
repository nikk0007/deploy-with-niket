# STRING (str)
# Scenario: a monitoring script storing server name, region, and a log entry.

server_name = "prod-api-server-01"
region = "ap-south-1"
log_entry = "ERROR: Connection timeout at 14:32:07"

print(f"Server Name : {server_name}")
print(f"Region      : {region}")
print(f"Log Entry   : {log_entry}")

# Strings are IMMUTABLE - once created, they cannot be changed in place.
# Any "change" actually creates a new string in memory.

# ---------------------------------------------------------------
# Indexing - every character has a position, starting from 0
# ---------------------------------------------------------------
# log_entry = "ERROR: Connection timeout at 14:32:07"
print(f"First character (log_entry[0])      : {log_entry[0]}")
print(f"5th character (log_entry[4])        : {log_entry[4]}")
print(f"Last character (log_entry[-1])      : {log_entry[-1]}")

# ---------------------------------------------------------------
# Slicing - [start : end : step]
# Note: the 'end' index is NOT included.
# ---------------------------------------------------------------
print(f"log_entry[0:5]   -> {log_entry[0:5]}")
print(f"log_entry[:5]    -> {log_entry[:5]}")
print(f"log_entry[7:]    -> {log_entry[7:]}")
print(f"log_entry[::2]   -> {log_entry[::2]}")
print(f"log_entry[::-1]  -> {log_entry[::-1]}")

# ---------------------------------------------------------------
# String methods used in production scripts
# ---------------------------------------------------------------
print(f"Uppercase server name          : {server_name.upper()}")
print(f"Starts with 'ERROR'?           : {log_entry.startswith('ERROR')}")
print(f"Split region                   : {region.split('-')}")
print(f"Strip whitespace               : {'  ap-south-1  '.strip()}")
print(f"Replace ERROR with ALERT       : {log_entry.replace('ERROR', 'ALERT')}")

# f-strings - dynamic messages (URLs, logs, Slack alerts, etc.)
message = f"Deploying to {region}"
print(f"Generated message              : {message}")