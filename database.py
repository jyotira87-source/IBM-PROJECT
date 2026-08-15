"""
EduRecommend AI - Database Module
Handles SQLite database creation and course data loading
"""

import sqlite3
import os
import pandas as pd

# Database file path
DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'database', 'edurecommend.db')
DATA_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data', 'courses.csv')


def get_connection():
    """Create and return a database connection."""
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def create_database():
    """
    Create the database and courses table if it doesn't exist.
    Load data from CSV file into the database.
    """
    conn = get_connection()
    cursor = conn.cursor()

    # Create courses table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS courses (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            category TEXT NOT NULL,
            description TEXT,
            skills TEXT,
            difficulty TEXT,
            duration INTEGER,
            rating REAL
        )
    ''')

    # Check if data already exists
    cursor.execute('SELECT COUNT(*) FROM courses')
    count = cursor.fetchone()[0]

    if count == 0:
        # Load data from CSV
        if os.path.exists(DATA_PATH):
            df = pd.read_csv(DATA_PATH)
            for _, row in df.iterrows():
                cursor.execute('''
                    INSERT INTO courses (id, name, category, description, skills, difficulty, duration, rating)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                ''', (
                    int(row['course_id']),
                    row['course_name'],
                    row['category'],
                    row['description'],
                    row['skills'],
                    row['difficulty'],
                    int(row['duration']),
                    float(row['rating'])
                ))
            print(f"Loaded {len(df)} courses into database.")
        else:
            print(f"Warning: Courses data file not found at {DATA_PATH}")
    else:
        print(f"Database already contains {count} courses.")

    conn.commit()
    conn.close()


def get_all_courses():
    """Retrieve all courses from the database."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM courses ORDER BY id')
    rows = cursor.fetchall()
    conn.close()
    return [dict(row) for row in rows]


def get_course_by_id(course_id):
    """Retrieve a single course by its ID."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM courses WHERE id = ?', (course_id,))
    row = cursor.fetchone()
    conn.close()
    return dict(row) if row else None


def get_categories():
    """Get unique course categories."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT DISTINCT category FROM courses ORDER BY category')
    rows = cursor.fetchall()
    conn.close()
    return [row['category'] for row in rows]


def get_difficulty_levels():
    """Get unique difficulty levels."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT DISTINCT difficulty FROM courses ORDER BY difficulty')
    rows = cursor.fetchall()
    conn.close()
    return [row['difficulty'] for row in rows]


def get_statistics():
    """Get dashboard statistics from the database."""
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute('SELECT COUNT(*) FROM courses')
    total_courses = cursor.fetchone()[0]

    cursor.execute('SELECT COUNT(DISTINCT category) FROM courses')
    total_categories = cursor.fetchone()[0]

    cursor.execute('SELECT AVG(rating) FROM courses')
    avg_rating = cursor.fetchone()[0]

    conn.close()
    return {
        'total_courses': total_courses,
        'total_categories': total_categories,
        'avg_rating': round(avg_rating, 2) if avg_rating else 0
    }


if __name__ == '__main__':
    create_database()
    print("Database setup complete.")