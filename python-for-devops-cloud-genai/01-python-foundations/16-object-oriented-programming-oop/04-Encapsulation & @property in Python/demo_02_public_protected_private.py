# demo_02_public_protected_private.py
# ============================================================
# VIDEO DEMO — Parts 3, 5 & 6
# Show: Public / Protected (_) / Private (__) attributes
# Use LLMClient as the example class
# ============================================================

class LLMClient:

    def __init__(self, model, api_key, internal_cache_size):
        # PUBLIC — safe to read and modify freely
        self.model = model

        # PROTECTED — internal detail, please don't touch from outside
        self._api_key = api_key

        # PRIVATE (name mangling) — avoid accidental collision in subclasses
        self.__cache_size = internal_cache_size

    def show_config(self):
        print(f"Model       : {self.model}")
        print(f"API Key     : {self._api_key}")
        print(f"Cache Size  : {self.__cache_size}")


client = LLMClient("gpt-4o", "sk-abc123", 512)
client.show_config()


# -------------------------------------------------------
# PUBLIC — anyone reads and writes, no restriction
# -------------------------------------------------------

print("\n--- Public attribute ---")
print("client.model:", client.model)
client.model = "gpt-4o-mini"      # works fine
print("After change:", client.model)


# -------------------------------------------------------
# PROTECTED — accessible, but the underscore is a signal
# "Please don't touch this from outside the class"
# -------------------------------------------------------

print("\n--- Protected attribute (single underscore) ---")
print("client._api_key:", client._api_key)     # works — Python does NOT block this
client._api_key = "sk-new-key"                 # also works
print("After change:", client._api_key)
print("(The _ is just a convention. Python does not enforce it.)")


# -------------------------------------------------------
# PRIVATE (name mangling) — __cache_size becomes _LLMClient__cache_size
# -------------------------------------------------------

print("\n--- Private attribute (double underscore / name mangling) ---")

try:
    print(client.__cache_size)    # AttributeError — this name does not exist
except AttributeError as e:
    print("AttributeError:", e)

# But the data is still accessible via the mangled name
print("client._LLMClient__cache_size:", client._LLMClient__cache_size)
print("(Python is NOT hiding it. Name mangling, not a fortress.)")


# -------------------------------------------------------
# SUMMARY — show as a table on screen
# -------------------------------------------------------

print("\n--- Summary ---")
print(f"{'Attribute':<22} | Access Level")
print("-" * 45)
print(f"{'model (no prefix)':<22} | Public — anyone reads and writes")
print(f"{'_api_key (one _)':<22} | Protected by convention — internal use")
print(f"{'__cache_size (two _)':<22} | Name mangling — collision prevention")
