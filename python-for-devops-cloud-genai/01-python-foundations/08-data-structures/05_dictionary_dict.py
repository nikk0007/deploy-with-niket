# DICTIONARY (dict)
# used for AWS API responses, Kubernetes configs,
# CI/CD environment variable maps, and more.

server_config = {
    "hostname": "prod-api-01",
    "region": "ap-south-1",
    "port": 8080,
    "replicas": 3
}

print(f"Initial Server Configuration : {server_config}")

# Keys are unique. Values can be anything (str, int, list, dict, etc.)

# ---------------------------------------------------------------
# Accessing values
# ---------------------------------------------------------------

print(f"Region              : {server_config['region']}")
print(f"Port                : {server_config['port']}")

# Direct bracket access on a missing key raises KeyError and crashes
# the program. Uncomment to see it:
# print(server_config["timeout"])   # KeyError: 'timeout'

# Safe way - use .get() with a default value

print(f"Region (.get)      : {server_config.get('region')}") 
print(f"Timeout (.get)      : {server_config.get('timeout')}") # default value is not mandatory, returns None if key is missing
print(f"Timeout (.get)      : {server_config.get('timeout', 30)}")
print(f"Environment (.get)  : {server_config.get('env', 'staging')}")

# ---------------------------------------------------------------
# Common operations
# ---------------------------------------------------------------

server_config["replicas"] = 5              # update existing key
server_config["env"] = "production"        # add a new key

print(f"After update/add    : {server_config}")

del server_config["port"]                  # delete a key

print(f"After deleting port : {server_config}")

removed_value = server_config.pop("region")  # remove and return

print(f"Removed value       : {removed_value}")
print(f"After pop()         : {server_config}")

print(f"Dictionary Keys     : {list(server_config.keys())}")
print(f"Dictionary Values   : {list(server_config.values())}")
print(f"Key-Value Pairs     : {list(server_config.items())}")

server_config.update({"replicas": 10, "timeout": 60})   # bulk update

print(f"After bulk update   : {server_config}")

# ---------------------------------------------------------------
# Nested dictionary - real-world API/config structure
# ---------------------------------------------------------------

k8s_deployment = {
    "name": "payment-api",
    "replicas": 3,
    "containers": [
        {"name": "api", "image": "payment-api:v2.1", "port": 8080},
        {
            "name": "fluent-bit",
            "image": "fluent/fluent-bit:2.2",
            "port": 2020
        }
    ],
    "labels": {
        "team": "payments",
        "env": "prod"
    }
}

print(f"Container Image 1     : {k8s_deployment['containers'][0]['image']}")
print(f"Container Image 2     : {k8s_deployment['containers'][1]['image']}")
print(f"Team Label          : {k8s_deployment['labels']['team']}")