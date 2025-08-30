"""
Buggy Script - Week 7
Fetches assignments by course name from the assignment_planner_expanded.db
"""

import sqlite3

def get_assignments_by_course(course_name):
    conn = sqlite3.connect("assignment_planner_expanded.db")
    cursor = conn.cursor()
    query = f"SELECT title FROM assignments WHERE course = '{course_name}'"  # Incorrect column name, injection risk
    cursor.execute(query)
    results = cursor.fetchall()
    conn.close()
    return results

# Example call (may cause errors or return nothing)
print(get_assignments_by_course("Databases"))
