# LIST (list)
# Scenario: monitoring system tracking running servers across regions.

active_servers = ["server-01", "server-02", "server-03"]
open_ports = [22, 80, 443, 8080]

print(f"Active Servers : {active_servers}")
print(f"Open Ports     : {open_ports}")

# Lists are ORDERED  -> position matters
# Lists are MUTABLE  -> can add, remove, change items

# ---------------------------------------------------------------
# Common operations
# ---------------------------------------------------------------

active_servers.append("server-04")        # add at the end
print(f"After append('server-04')        : {active_servers}")

active_servers.insert(0, "server-00")     # add at a specific position
print(f"After insert(0, 'server-00')     : {active_servers}")

active_servers.remove("server-02")        # remove by value
print(f"After remove('server-02')        : {active_servers}")

last_removed = active_servers.pop()       # remove (and return) last item
print(f"Removed server                  : {last_removed}")
print(f"List after pop()               : {active_servers}")

print(f"Number of active servers       : {len(active_servers)}")
print(f"Is 'server-01' present?        : {'server-01' in active_servers}")

active_servers.sort()                     # sort the list
print(f"After sort()                   : {active_servers}")

# ---------------------------------------------------------------
# Indexing & slicing work just like strings
# ---------------------------------------------------------------

print(f"First server (active_servers[0])   : {active_servers[0]}")
print(f"Last server (active_servers[-1])   : {active_servers[-1]}")
