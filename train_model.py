"""
EduRecommend AI - Model Training Script
Trains a content-based recommendation model using TF-IDF and Cosine Similarity

Usage:
    python train_model.py

This script:
1. Loads courses from CSV
2. Combines course text fields (name, category, description, skills, difficulty)
3. Creates TF-IDF vectors from the combined text
4. Computes cosine similarity matrix
5. Saves the model and vectorizer using pickle
"""

import os
import pickle
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import warnings
warnings.filterwarnings('ignore')

# Paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(BASE_DIR, 'data', 'courses.csv')
MODEL_DIR = os.path.join(BASE_DIR, 'model')
MODEL_PATH = os.path.join(MODEL_DIR, 'recommender.pkl')


def load_and_clean_data():
    """Load course data and clean missing values."""
    print("Loading course data...")
    df = pd.read_csv(DATA_PATH)

    # Fill missing values with empty string
    df = df.fillna('')
    
    print(f"Loaded {len(df)} courses.")
    return df


def combine_course_text(row):
    """
    Combine all relevant text fields of a course into a single string.
    This combined text is used for TF-IDF vectorization.
    """
    # Combine course name, category, description, skills, and difficulty
    text_fields = [
        str(row['course_name']),
        str(row['category']),
        str(row['description']),
        str(row['skills']),
        str(row['difficulty'])
    ]
    return ' '.join(text_fields)


def build_tfidf_matrix(df):
    """
    Build TF-IDF matrix from combined course text.
    
    TF-IDF (Term Frequency - Inverse Document Frequency):
    - Term Frequency: How often a word appears in a document
    - Inverse Document Frequency: How rare a word is across all documents
    - Product gives high weight to words that appear frequently in a document
      but rarely across the corpus
    """
    print("Creating combined course text for TF-IDF...")
    df['combined_text'] = df.apply(combine_course_text, axis=1)
    
    print("Building TF-IDF matrix...")
    # Create TF-IDF vectorizer
    # Remove common English stop words to focus on meaningful terms
    vectorizer = TfidfVectorizer(
        stop_words='english',
        max_features=5000,  # Limit vocabulary to most important 5000 words
        max_df=0.8,        # Ignore terms that appear in >80% of documents
        min_df=2           # Ignore terms that appear in <2 documents
    )
    
    # Fit and transform the course text to TF-IDF vectors
    tfidf_matrix = vectorizer.fit_transform(df['combined_text'])
    
    print(f"TF-IDF matrix shape: {tfidf_matrix.shape}")
    print(f"Vocabulary size: {len(vectorizer.get_feature_names_out())}")
    
    return vectorizer, tfidf_matrix, df


def compute_similarity(tfidf_matrix):
    """
    Compute cosine similarity between all pairs of courses.
    
    Cosine Similarity measures the cosine of the angle between two vectors.
    - 1.0 = identical vectors (very similar)
    - 0.0 = orthogonal vectors (no similarity)
    - -1.0 = opposite vectors (dissimilar)
    For TF-IDF vectors, values range from 0 to 1.
    """
    print("Computing cosine similarity matrix...")
    similarity_matrix = cosine_similarity(tfidf_matrix)
    print(f"Similarity matrix shape: {similarity_matrix.shape}")
    return similarity_matrix


def save_model(vectorizer, tfidf_matrix, similarity_matrix, df):
    """Save the trained model components to disk."""
    print("Saving model...")
    os.makedirs(MODEL_DIR, exist_ok=True)
    
    model_data = {
        'vectorizer': vectorizer,
        'tfidf_matrix': tfidf_matrix,
        'similarity_matrix': similarity_matrix,
        'courses': df.to_dict('records'),
        'course_count': len(df)
    }
    
    with open(MODEL_PATH, 'wb') as f:
        pickle.dump(model_data, f)
    
    print(f"Model saved to {MODEL_PATH}")


def evaluate_model(df, similarity_matrix):
    """
    Simple evaluation of the recommendation model.
    
    Since this is a content-based system without user interaction data,
    we evaluate based on:
    1. Average similarity between courses in the same category
    2. Average similarity between courses in different categories
    
    A good content-based system should show higher similarity within
    categories than across categories.
    """
    print("\n--- Model Evaluation ---")
    
    # Calculate average intra-category similarity
    categories = df['category'].unique()
    intra_similarities = []
    
    for category in categories:
        cat_indices = df[df['category'] == category].index.tolist()
        if len(cat_indices) > 1:
            for i in range(len(cat_indices)):
                for j in range(i + 1, len(cat_indices)):
                    intra_similarities.append(
                        similarity_matrix[cat_indices[i]][cat_indices[j]]
                    )
    
    avg_intra = sum(intra_similarities) / len(intra_similarities) if intra_similarities else 0
    
    # Calculate average inter-category similarity (sample)
    import random
    inter_similarities = []
    all_indices = list(range(len(df)))
    random.seed(42)
    
    for _ in range(1000):
        i, j = random.sample(all_indices, 2)
        if df.iloc[i]['category'] != df.iloc[j]['category']:
            inter_similarities.append(similarity_matrix[i][j])
    
    avg_inter = sum(inter_similarities) / len(inter_similarities) if inter_similarities else 0
    
    print(f"Average similarity WITHIN same category: {avg_intra:.4f}")
    print(f"Average similarity ACROSS different categories: {avg_inter:.4f}")
    print(f"Ratio (intra/inter): {(avg_intra/avg_inter):.2f}x")
    print("Expected: Higher similarity within categories indicates good content separation.\n")
    
    # Also report average rating (as a quality indicator)
    print(f"Dataset Stats:")
    print(f"  Total courses: {len(df)}")
    print(f"  Categories: {len(categories)}")
    print(f"  Average rating: {df['rating'].mean():.2f}")
    print(f"  Rating range: {df['rating'].min():.2f} - {df['rating'].max():.2f}")
    print(f"  Average duration: {df['duration'].mean():.1f} hours")


def main():
    """Main training pipeline."""
    print("=" * 50)
    print("EduRecommend AI - Model Training")
    print("=" * 50)
    
    # Step 1: Load data
    df = load_and_clean_data()
    
    # Step 2: Build TF-IDF matrix
    vectorizer, tfidf_matrix, df = build_tfidf_matrix(df)
    
    # Step 3: Compute cosine similarity
    similarity_matrix = compute_similarity(tfidf_matrix)
    
    # Step 4: Save model
    save_model(vectorizer, tfidf_matrix, similarity_matrix, df)
    
    # Step 5: Evaluate
    evaluate_model(df, similarity_matrix)
    
    print("Model training complete!")


if __name__ == '__main__':
    main()