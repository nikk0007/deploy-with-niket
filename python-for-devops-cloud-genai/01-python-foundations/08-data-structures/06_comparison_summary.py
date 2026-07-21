# QUICK COMPARISON
# A single script that builds each data type

# -------------------------------------------------------------------------
# Quick Comparison
#
# Type    Ordered   Mutable   Duplicates   Best Used For
# -----   --------  --------  -----------  -------------------------
# str     Yes       No        Yes          Text data
# list    Yes       Yes       Yes          Ordered, growing collections
# tuple   Yes       No        Yes          Fixed records
# set     No        Yes       No           Unique values
# dict    Yes*      Yes       Keys: No     Named fields (JSON, configs, APIs)
#
# * Dictionaries preserve insertion order in Python 3.7+.
# -------------------------------------------------------------------------

my_string = "prod-api-server-01"
my_list = ["server-01", "server-02", "server-03"]
my_tuple = ("prod-db.internal", 5432)
my_set = {"ap-south-1", "us-east-1"}
my_dictionary = {"hostname": "prod-api-01", "port": 8080}

print("str   ->", my_string, "| type:", type(my_string).__name__)
print("list  ->", my_list, "| type:", type(my_list).__name__)
print("tuple ->", my_tuple, "| type:", type(my_tuple).__name__)
print("set   ->", my_set, "| type:", type(my_set).__name__)
print("dict  ->", my_dictionary, "| type:", type(my_dictionary).__name__)
