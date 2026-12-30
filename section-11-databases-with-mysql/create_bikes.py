from db import connect

connection = connect()
cursor = connection.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS bikes (
        id INT AUTO_INCREMENT PRIMARY KEY,
        name VARCHAR(50) NOT NULL CHECK (name <> ''),
        price DECIMAL(10, 2) NOT NULL,
        free BOOLEAN NOT NULL DEFAULT TRUE
    )
""")

print("The bikes table is ready.")
cursor.close()
connection.close()
