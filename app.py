"""
EduRecommend AI - Main Flask Application
Intelligent E-Learning Recommendation System

This is the main entry point for the web application.
It handles:
- Homepage with student input form
- Recommendation generation using ML model
- Course explorer with search and filtering
- Dashboard statistics
"""

import os
import pickle
import numpy as np
from flask import Flask, render_template, request, jsonify

import database
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

app = Flask(__name__)

# Paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, 'model', 'recommender.pkl')

# Global variable to store the loaded model
model = None


def load_model():
    """Load the trained recommendation model from disk."""
    global model
    try:
        with open(MODEL_PATH, 'rb') as f:
            model = pickle.load(f)
        print(f"Model loaded successfully. {model['course_count']} courses available.")
        return True
    except FileNotFoundError:
        print("Warning: Model file not found. Please run train_model.py first.")
        model = None
        return False
    except Exception as e:
        print(f"Error loading model: {e}")
        model = None
        return False


def get_recommendations(student_interests, student_skills, student_difficulty, student_goal, top_n=5):
    """
    Generate course recommendations based on student input.
    
    This function:
    1. Creates a student profile from their input
    2. Converts the profile to TF-IDF vector using the trained vectorizer
    3. Computes cosine similarity between the student profile and all courses
    4. Returns the top N most similar courses
    
    Parameters:
    - student_interests: str (e.g., "Data Science")
    - student_skills: str (e.g., "Python, SQL")
    - student_difficulty: str (e.g., "Intermediate")
    - student_goal: str (e.g., "Become a Data Scientist")
    - top_n: int (number of recommendations)
    
    Returns:
    - List of dictionaries containing recommended courses with similarity scores
    """
    if model is None:
        if not load_model():
            return []
    
    # Create student profile by combining all inputs
    student_profile = f"{student_interests} {student_skills} {student_difficulty} {student_goal}"
    
    # Convert student profile to TF-IDF vector
    student_vector = model['vectorizer'].transform([student_profile])
    
    # Compute cosine similarity between student profile and all courses
    similarities = cosine_similarity(student_vector, model['tfidf_matrix'])[0]
    
    # Get top N most similar courses (excluding self if there were exact matches)
    top_indices = similarities.argsort()[-top_n:][::-1]
    
    recommendations = []
    for idx in top_indices:
        course = model['courses'][idx]
        similarity_score = similarities[idx]
        
        # Generate explanation based on matching keywords
        explanation = generate_explanation(course, student_interests, student_skills, student_goal)
        
        recommendations.append({
            'id': course['course_id'],
            'name': course['course_name'],
            'category': course['category'],
            'description': course['description'],
            'skills': course['skills'],
            'difficulty': course['difficulty'],
            'duration': course['duration'],
            'rating': course['rating'],
            'similarity': round(float(similarity_score * 100), 1),
            'explanation': explanation
        })
    
    return recommendations


def generate_explanation(course, interests, skills, goal):
    """
    Generate a human-readable explanation for why a course was recommended.
    The explanation is based on actual matching keywords between student input and course data.
    """
    # Convert to lowercase for matching
    course_text = f"{course['course_name']} {course['category']} {course['description']} {course['skills']}".lower()
    
    matching_parts = []
    
    # Check for interest matches
    interest_words = interests.lower().strip()
    if interest_words and interest_words != 'none' and interest_words in course_text:
        matching_parts.append(f"matches your interest in {interests}")
    
    # Check for skill matches
    student_skills_list = [s.strip().lower() for s in skills.split(',') if s.strip()]
    matched_skills = []
    for skill in student_skills_list:
        if skill and skill != 'none' and skill in course_text:
            matched_skills.append(skill)
    
    if matched_skills:
        # Capitalize first letter of each matched skill for display
        skills_str = ', '.join(s.capitalize() for s in matched_skills[:3])
        matching_parts.append(f"covers your skills: {skills_str}")
    
    # Check for goal matches
    goal_words = goal.lower().strip()
    if goal_words and goal_words != 'none' and goal_words in course_text:
        matching_parts.append(f"aligns with your goal to {goal.lower()}")
    
    # Check difficulty match
    if course['difficulty'].lower() == 'beginner' and course['difficulty'].lower() in course_text:
        matching_parts.append(f"is at {course['difficulty']} level as requested")
    elif course['difficulty'].lower() in ['intermediate', 'advanced']:
        matching_parts.append(f"offers {course['difficulty']} level content")
    
    # Build the explanation
    if matching_parts:
        explanation = "Recommended because this course " + " and ".join(matching_parts) + "."
    else:
        # Fallback: based on content similarity
        explanation = f"Recommended because this course shares relevant content with your interests in {interests}."
    
    return explanation


@app.route('/')
def index():
    """Homepage - displays the student input form and dashboard statistics."""
    # Initialize database if needed
    database.create_database()
    
    # Get statistics for dashboard
    stats = database.get_statistics()
    
    # Get categories and difficulty levels for form options
    categories = database.get_categories()
    difficulty_levels = database.get_difficulty_levels()
    
    return render_template('index.html', 
                         stats=stats,
                         categories=categories,
                         difficulty_levels=difficulty_levels)


@app.route('/recommend', methods=['POST'])
def recommend():
    """
    Handle recommendation requests.
    Takes student input from the form and returns course recommendations.
    """
    try:
        # Get student input from form
        interests = request.form.get('interests', '').strip()
        skills = request.form.get('skills', '').strip()
        difficulty = request.form.get('difficulty', '').strip()
        goal = request.form.get('goal', '').strip()
        
        # Validate input
        if not interests and not skills and not goal:
            return render_template('recommendations.html', 
                                error="Please enter at least your interests, skills, or learning goal to get recommendations.",
                                student_input={
                                    'interests': interests,
                                    'skills': skills,
                                    'difficulty': difficulty,
                                    'goal': goal
                                })
        
        # Try to load model if not loaded
        if model is None:
            load_model()
        
        # Check if model is available
        if model is None:
            return render_template('recommendations.html',
                                error="The recommendation model is not available. Please run 'python train_model.py' first.",
                                student_input={
                                    'interests': interests,
                                    'skills': skills,
                                    'difficulty': difficulty,
                                    'goal': goal
                                })
        
        # Get recommendations
        recommendations = get_recommendations(interests, skills, difficulty, goal)
        
        if not recommendations:
            return render_template('recommendations.html',
                                error="No matching courses found. Please try different interests or skills.",
                                student_input={
                                    'interests': interests,
                                    'skills': skills,
                                    'difficulty': difficulty,
                                    'goal': goal
                                })
        
        return render_template('recommendations.html',
                             recommendations=recommendations,
                             student_input={
                                 'interests': interests,
                                 'skills': skills,
                                 'difficulty': difficulty,
                                 'goal': goal
                             })
    
    except Exception as e:
        return render_template('recommendations.html',
                             error=f"An error occurred: {str(e)}. Please try again.",
                             student_input={
                                 'interests': request.form.get('interests', ''),
                                 'skills': request.form.get('skills', ''),
                                 'difficulty': request.form.get('difficulty', ''),
                                 'goal': request.form.get('goal', '')
                             })


@app.route('/courses')
def courses():
    """Course Explorer page - shows all courses with search and filtering."""
    database.create_database()
    
    # Get filter parameters
    category_filter = request.args.get('category', '')
    difficulty_filter = request.args.get('difficulty', '')
    search_query = request.args.get('search', '').strip()
    
    # Get all courses
    all_courses = database.get_all_courses()
    
    # Apply filters
    filtered_courses = all_courses
    
    if category_filter:
        filtered_courses = [c for c in filtered_courses if c['category'] == category_filter]
    
    if difficulty_filter:
        filtered_courses = [c for c in filtered_courses if c['difficulty'] == difficulty_filter]
    
    if search_query:
        query = search_query.lower()
        filtered_courses = [
            c for c in filtered_courses 
            if query in c['name'].lower() 
            or query in c['description'].lower()
            or query in c['skills'].lower()
            or query in c['category'].lower()
        ]
    
    # Get categories and difficulty levels for filter dropdowns
    categories = database.get_categories()
    difficulty_levels = database.get_difficulty_levels()
    
    return render_template('courses.html',
                         courses=filtered_courses,
                         categories=categories,
                         difficulty_levels=difficulty_levels,
                         selected_category=category_filter,
                         selected_difficulty=difficulty_filter,
                         search_query=search_query,
                         total_count=len(all_courses),
                         filtered_count=len(filtered_courses))


@app.route('/api/stats')
def api_stats():
    """API endpoint for dashboard statistics."""
    stats = database.get_statistics()
    stats['algorithm'] = 'TF-IDF + Cosine Similarity'
    if model:
        stats['vocabulary_size'] = len(model['vectorizer'].get_feature_names_out())
    else:
        stats['vocabulary_size'] = 0
    return jsonify(stats)


@app.route('/api/course/<int:course_id>')
def api_course(course_id):
    """API endpoint for fetching a single course details."""
    course = database.get_course_by_id(course_id)
    if course:
        return jsonify(course)
    return jsonify({'error': 'Course not found'}), 404


# Initialize model on startup
load_model()

if __name__ == '__main__':
    # Create database on first run
    database.create_database()
    print("Starting EduRecommend AI...")
    app.run(debug=True, host='0.0.0.0', port=5000)