import oracledb

def load_properties(filepath="db.properties"):
  props = {}
  with open(filepath, "r") as f:
    for line in f:
      line = line.strip()
      if line and not line.startswith("#"):
        key, value = line.split("=", 1)
        props[key.strip()] = value.strip()
  return props


# Load properties
config = load_properties("db.properties")

# Establish the connection
connection = oracledb.connect(
    user=config["db.user"],
    password=config["db.password"],
    dsn=config["db.dsn"],
)

print("Successfully connected to Oracle Database!")

# Example query
with connection.cursor() as cursor:
  cursor.execute("SELECT sysdate FROM dual")
  for row in cursor:
    print(row)

connection.close()