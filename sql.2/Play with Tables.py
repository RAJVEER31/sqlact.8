#You are part of the Data Analytics team of the Mavericks Cricket Team. A database is provided to you that consists of all the details and statistics of the team. For analysing the data of the Matches table, perform the following tasks using SQL.
import sqlite3
# Connect to the SQLite database
conn = sqlite3.connect('database.sqlite')  # Replace with your database file
# Create a cursor object to interact with the database
cursor = conn.cursor()
# Task 1: Find the total number of matches played by the Mavericks Cricket Team.
cursor.execute("SELECT COUNT(*) FROM Match;")
total_matches = cursor.fetchone()[0]
print(f"Total number of matches played by the Mavericks Cricket Team: {total_matches}")
# Task 2: Find the total number of matches won by the Mavericks Cricket Team.
cursor.execute("SELECT COUNT(*) FROM Match WHERE Win_Type= 1;")
matches_won = cursor.fetchone()[0]
print(f"Total number of matches won by the Mavericks Cricket Team: {matches_won}")
# Task 3: Find the total number of matches lost by the Mavericks Cricket Team.
cursor.execute("SELECT COUNT(*) FROM Match WHERE Win_Type != 'Mavericks' AND Win_Type IS NOT 1;")
matches_lost = cursor.fetchone()[0]
print(f"Total number of matches lost by the Mavericks Cricket Team: {matches_lost}")
# Task 4: Find the total number of matches played in each season by the Mavericks Cricket Team. 
cursor.execute("SELECT Season_Id, COUNT(*) FROM Match GROUP BY Season_Id;") 
matches_per_season = cursor.fetchall()
print("\nTotal number of matches played in each season by the Mavericks Cricket Team:")
for season in matches_per_season:
    print(f"Season_Id: {season[0]}, Matches Played: {season[1]}")
# Close the database connection
conn.close()