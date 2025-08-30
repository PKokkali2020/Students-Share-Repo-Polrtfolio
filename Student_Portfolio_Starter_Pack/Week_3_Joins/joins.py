"""
Week 3: JOINs and Cartesian Logic
This script connects to 'assignment_planner_expanded.db' and allows you to perform SQL JOINs.
"""

import sqlite3

# Connect to the expanded database
conn = sqlite3.connect("assignment_planner_expanded.db")
cursor = conn.cursor()

# Example: list all assignments with their course ID (not joined yet)
query = "SELECT * FROM assignments;"

cursor.execute(query)
results = cursor.fetchall()

for row in results:
    print(row)

# TODO: Write a JOIN query to show assignment titles, course names, and instructors.

conn.close()
