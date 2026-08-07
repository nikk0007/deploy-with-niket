# ============================================================
# Multiple except Blocks
# ============================================================

print("=" * 60)
print("DEMO 02: Multiple except Blocks")
print("=" * 60)


def get_cluster_info(scenario):

    try:
        # ----------------------------------------------------
        # Scenario 1: Configuration file is missing
        # This raises FileNotFoundError.
        # ----------------------------------------------------
        if scenario == "file":
            open("cluster_config.yaml")

        # ----------------------------------------------------
        # Scenario 2: Invalid number in configuration
        # int("three") raises ValueError.
        # ----------------------------------------------------
        elif scenario == "number":
            replicas = int("three")

        # ----------------------------------------------------
        # Scenario 3: Required configuration is missing
        # Accessing a missing dictionary key raises KeyError.
        # ----------------------------------------------------
        elif scenario == "key":
            cluster = {
                "name": "production-cluster"
            }

            print(cluster["region"])

        # ----------------------------------------------------
        # Scenario 4: Everything works successfully
        # No exception is raised.
        # ----------------------------------------------------
        elif scenario == "success":
            print("Cluster information loaded successfully.")

    # Handles missing files
    except FileNotFoundError:
        print("Configuration file not found.")

    # Handles invalid values (for example converting text to int)
    except ValueError:
        print("Invalid number.")

    # Handles missing dictionary keys
    except KeyError:
        print("Required configuration is missing.")


# ------------------------------------------------------------
# Run all scenarios one by one
# ------------------------------------------------------------

scenarios = [
    "success",
    "file",
    "number",
    "key"
]

for scenario in scenarios:
    print(f"\nScenario: {scenario}")
    get_cluster_info(scenario)

print("\nDemo complete.")