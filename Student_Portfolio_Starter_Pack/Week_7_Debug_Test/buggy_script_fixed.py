"""
Fixed Script - Week 7
Safely fetches assignment titles based on course name using JOINs and error handling.
"""

import sqlite3

def get_assignments_by_course(course_name):
    try:
        conn = sqlite3.connect("assignment_planner_expanded.db")
        cursor = conn.cursor()
        query = """
        SELECT assignments.title
        FROM assignments
        JOIN courses ON assignments.course_id = courses.id
        WHERE courses.name = ?
        """
        cursor.execute(query, (course_name,))
        results = cursor.fetchall()
        conn.close()
        return results
    except Exception as e:
        return f"Error: {e}"

# Example call
if __name__ == "__main__":
    print(get_assignments_by_course("Databases"))
