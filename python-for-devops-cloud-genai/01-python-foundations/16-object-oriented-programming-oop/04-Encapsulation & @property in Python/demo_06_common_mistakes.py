# demo_06_common_mistakes.py
# ============================================================
# VIDEO DEMO — Common Mistakes Section
# Show each mistake LIVE — let the student see the problem,
# then immediately show the Pythonic fix
# ============================================================


# ===========================================================
# MISTAKE 1: Everything public — no validation
# ===========================================================

print("=== Mistake 1: Everything public, no validation ===")


class ClusterNoValidation:
    def __init__(self, name, node_count):
        self.name = name
        self.node_count = node_count


c = ClusterNoValidation("prod", 5)
c.node_count = -999     # silently accepted
c.name = ""             # silently accepted

print("node_count:", c.node_count)   # -999 — the object is now broken
print("name:", repr(c.name))         # '' — also broken
print("No error was raised. This will cause a bug somewhere else later.\n")


# ===========================================================
# MISTAKE 2: Everything double underscore — over-engineering
# ===========================================================

print("=== Mistake 2: Over-protecting with __ ===")


class ClusterOverEngineered:
    def __init__(self, name, region, node_count, version):
        self.__name = name          # unnecessary for most attributes
        self.__region = region      # unnecessary
        self.__node_count = node_count  # only this might need validation
        self.__version = version    # unnecessary

    def get_name(self):             # Java-style getter — also unnecessary
        return self.__name


c2 = ClusterOverEngineered("prod", "ap-south-1", 5, "1.32")
print("Name via getter:", c2.get_name())
print("This works, but it's verbose, un-Pythonic, and adds no real protection.")
print("Use _ for internal details. Reserve __ for true inheritance collision cases.\n")


# ===========================================================
# MISTAKE 3: Java-style get_/set_ methods instead of @property
# ===========================================================

print("=== Mistake 3: Java-style getters and setters ===")


class LLMClientJavaStyle:
    def __init__(self, temperature):
        self._temperature = temperature

    def get_temperature(self):          # ❌ un-Pythonic
        return self._temperature

    def set_temperature(self, value):   # ❌ un-Pythonic
        if not (0.0 <= value <= 2.0):
            raise ValueError("temperature must be 0.0 to 2.0")
        self._temperature = value


class LLMClientPythonic:
    def __init__(self, temperature):
        self._temperature = temperature

    @property
    def temperature(self):              # ✅ Pythonic
        return self._temperature

    @temperature.setter
    def temperature(self, value):       # ✅ Pythonic
        if not (0.0 <= value <= 2.0):
            raise ValueError("temperature must be 0.0 to 2.0")
        self._temperature = value


java_client = LLMClientJavaStyle(0.7)
java_client.set_temperature(1.2)
print("Java-style: client.get_temperature() ->", java_client.get_temperature())

py_client = LLMClientPythonic(0.7)
py_client.temperature = 1.2
print("Pythonic  : client.temperature      ->", py_client.temperature)
print("Same result. But the @property version reads like plain attribute access.\n")


# ===========================================================
# MISTAKE 4: Using __ for security — it's NOT private
# ===========================================================

print("=== Mistake 4: Thinking __ makes data truly private ===")


class LLMClientPrivate:
    def __init__(self, api_key):
        self.__api_key = api_key    # developer thinks this is secure


secure_client = LLMClientPrivate("sk-secret-key-123")

try:
    print(secure_client.__api_key)
except AttributeError:
    print("client.__api_key raises AttributeError — seems private!")

print("But this works:")
print("client._LLMClientPrivate__api_key ->", secure_client._LLMClientPrivate__api_key)
print("Name mangling is NOT security. It is collision prevention. Nothing more.")
