import mysql.connector

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Nan26@12345",
    database="insightiq"
)

cursor = connection.cursor()

cursor.execute("SELECT COUNT(*) FROM cleaned_superstore")

result = cursor.fetchone()

print("Total Records in Superstore:", result[0])

connection.close()