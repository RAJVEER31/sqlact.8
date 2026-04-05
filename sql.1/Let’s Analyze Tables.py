#Write a program to connect with the given SQLite database and print all the tables present inside the database. Then read table - Matches and analyse the columns of that table.
import sqlite3
# Connect to the SQLite database
conn = sqlite3.connect('database.sqlite')  # Replace with your database file
# Create a cursor object to interact with the database
cursor = conn.cursor()
# Fetch all table names from the database
cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
tables = cursor.fetchall()
print("Tables in the database:")
for table in tables:
    print(table[0])
# Read the Matches table and analyze its columns
cursor.execute("PRAGMA table_info(Matches);")
columns = cursor.fetchall()
print("\nColumns in the Matches table:")
for column in columns:
    print(f"Column Name: {column[1]}, Data Type: {column[2]}")
# Close the database connection
conn.close()