
class EC2Instance:
    pass

# Same class -> three different objects
web = EC2Instance()
db = EC2Instance()
jenkins = EC2Instance()

print("Class:", EC2Instance)
print("Web object:", web)
print("DB object:", db)
print("Jenkins object:", jenkins)

print("\nAre they the same object?")
print(web is db)   # False -> proof they are different objects
print(db is jenkins)   # False

print(type(web))   # <class '__main__.EC2Instance'>

