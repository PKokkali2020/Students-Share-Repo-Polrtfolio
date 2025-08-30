"""
Week 2: Database Query Task
Write SQL queries using sqlite3 to filter and retrieve data from the assignments table.
Connects to the provided assignment_planner.db file.
"""

import sqlite3

# Connect to the database
conn = sqlite3.connect("assignment_planner.db")
cursor = conn.cursor()

# Example query: Get all incomplete assignments
query = "SELECT * FROM assignments WHERE completed = 0;"

# Execute query
cursor.execute(query)
results = cursor.fetchall()

# Print results
for row in results:
    print(row)

# TODO: Write and run your own queries below this line


# Close connection
conn.close()
