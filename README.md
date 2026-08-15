# 🎓 EduRecommend AI

## Intelligent E-Learning Recommendation System

**Your AI-powered personalized learning assistant**

---

## 1. Project Title

**EduRecommend AI** — A content-based recommendation system that helps students find the perfect online courses based on their interests, skills, and learning goals.

---

## 2. Problem Statement

Students often struggle to find courses that match their interests and career goals. With thousands of courses available across different platforms, it's overwhelming to identify which courses are most relevant, at the right difficulty level, and aligned with what the student wants to learn. Many existing platforms use generic recommendation lists that don't consider an individual student's unique profile.

---

## 3. Solution

**EduRecommend AI** solves this problem by building an **AI-based content recommendation system** that:
- Takes a student's interests, skills, difficulty preference, and learning goal as input
- Creates a personalized "student profile" from this information
- Uses **TF-IDF vectorization** and **Cosine Similarity** to compare the student profile against all courses
- Returns the **Top 5 most relevant courses** with similarity scores and human-readable explanations

---

## 4. Technologies

| Technology | Purpose |
|------------|---------|
| **Python** | Core programming language |
| **Flask** | Web framework for the application |
| **SQLite** | Lightweight database for course data |
| **pandas** | Data loading and manipulation |
| **scikit-learn** | TF-IDF vectorization + Cosine Similarity |
| **HTML/CSS/JavaScript** | Frontend interface |

---

## 5. AI Algorithm

### Content-Based Recommendation System

The system uses a **content-based filtering** approach, which recommends courses based on the similarity between the student profile and course content.

### TF-IDF (Term Frequency — Inverse Document Frequency)

TF-IDF converts text into numerical vectors that represent how important each word is:

- **Term Frequency (TF):** How often a word appears in a document
- **Inverse Document Frequency (IDF):** How rare a word is across all documents

Words that appear frequently in one document but rarely across the corpus get higher weights.

For each course, we combine these text fields into a single string:
- Course name
- Category
- Description
- Skills
- Difficulty level

### Cosine Similarity

Cosine Similarity measures the angle between two vectors:

- **1.0** = identical vectors (very similar)
- **0.0** = orthogonal vectors (no similarity)

It tells us how similar the student profile is to each course in the TF-IDF feature space.

### Recommendation Flow

```
Student Input (Interests, Skills, Difficulty, Goal)
                    ↓
        Create Student Text Profile
                    ↓
        TF-IDF Vectorization
                    ↓
        Cosine Similarity
                    ↓
        Rank All Courses
                    ↓
    Top 5 Recommended Courses
```

---

## 6. Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Step 1: Clone or download the project

```bash
cd EduRecommend-AI
```

### Step 2: Install dependencies

```bash
pip install -r requirements.txt
```

This installs:
- Flask
- pandas
- scikit-learn
- numpy

---

## 7. Train the Model

The recommendation model must be trained before running the application:

```bash
python train_model.py
```

This script:
1. Loads `data/courses.csv` (200 demo courses)
2. Cleans the data and fills missing values
3. Combines course text fields (name, category, description, skills, difficulty)
4. Creates TF-IDF vectors
5. Computes the Cosine Similarity matrix
6. Saves the trained model to `model/recommender.pkl`

---

## 8. Run the Application

```bash
python app.py
```

Then open your browser and go to:

```
http://127.0.0.1:5000
```

The application will:
- Automatically create the SQLite database (`database/edurecommend.db`) if it doesn't exist
- Load the trained recommendation model
- Display the homepage with the student input form

---

## 9. Project Features

✅ **AI-Powered Recommendations** — TF-IDF + Cosine Similarity based content filtering  
✅ **Student Profile Input** — Interests, skills, difficulty level, learning goal  
✅ **Top 5 Recommendations** — With match percentages and explanations  
✅ **Course Explorer** — Browse all 200 courses  
✅ **Search & Filtering** — Search by keyword, filter by category and difficulty  
✅ **Dashboard Statistics** — Courses, categories, average rating, algorithm info  
✅ **Modern UI** — Clean cards, responsive layout, attractive design  
✅ **Error Handling** — Friendly messages for empty input, missing model, invalid selections  
✅ **SQLite Database** — Auto-created and populated on first run  
✅ **Model Evaluation** — Built-in similarity quality check after training  
✅ **Easy to Explain** — Clear code comments and simple architecture for presentations  

---

## 10. Dataset

The dataset (`data/courses.csv`) contains **200 demo courses** across **16 categories**:

- Programming
- Data Science
- Artificial Intelligence
- Web Development
- Cybersecurity
- Digital Marketing
- Cloud Computing
- Data Engineering
- IoT & Embedded Systems
- Game Development
- DevOps
- Mobile Development
- Software Engineering
- Computer Science
- Blockchain
- Business & Soft Skills

> **Note:** This is **synthetic demo data** created for the purpose of this class project. It is NOT a real public dataset. Real-world applications would use actual course data from platforms like Coursera, Udemy, or edX.

Each course has:
- Course ID
- Course Name
- Category
- Description
- Skills
- Difficulty (Beginner/Intermediate/Advanced)
- Duration (hours)
- Rating (1-5)

---

## 11. Project Structure

```
EduRecommend-AI/
│
├── app.py                 # Main Flask application
├── train_model.py         # Model training script
├── database.py             # SQLite database operations
├── requirements.txt        # Python dependencies
├── README.md              # Project documentation
│
├── data/
│   └── courses.csv        # Course dataset (200 courses)
│
├── model/
│   └── recommender.pkl    # Trained recommendation model
│
├── templates/             # HTML templates
│   ├── index.html         # Homepage with input form
│   ├── recommendations.html  # Recommendations display
│   └── courses.html       # Course explorer
│
├── static/                # Static assets
│   ├── style.css          # Stylesheet
│   └── script.js          # Frontend JavaScript
│
└── database/
    └── edurecommend.db    # SQLite database (auto-created)
```

---

## 12. Model Evaluation

The training script includes a simple built-in evaluation that shows:

1. **Average similarity WITHIN the same category** — Should be high (0.20)
2. **Average similarity ACROSS different categories** — Should be low (0.02)
3. **Ratio (intra/inter)** — 8.3x in our evaluation, indicating good separation of course topics

> **Important honesty note:** Since this is a content-based system without user interaction data (clicks, ratings by users, completions, etc.), we **cannot calculate** scientific metrics like Precision@K, Recall@K, or NDCG. Those metrics require ground-truth user-item interaction data which this demo dataset does not have.

---

## 13. Limitations

This simple version has the following limitations:

- **Content-based only:** Only uses course content similarity. Does not leverage what other similar students have chosen.
- **No collaborative filtering:** Doesn't learn from user behavior (enrollments, completions, ratings given).
- **No user accounts:** Can't persist a student's history or save favorites.
- **Synthetic dataset:** The demo dataset is generated for class purposes.
- **Static model:** The model doesn't adapt to new courses without retraining.
- **Simple text matching:** Doesn't understand synonyms well (e.g., "ML" vs "Machine Learning").

---

## 14. Future Improvements

| Improvement | Description |
|-------------|-------------|
| **Collaborative Filtering** | Recommend courses based on what similar students chose |
| **Hybrid Recommendation** | Combine content-based + collaborative filtering |
| **Deep Learning** | Use neural embeddings (BERT, sentence transformers) for better text understanding |
| **User Accounts** | Save student profiles and track course history |
| **Course Completion Tracking** | Use actual completion data for better recommendations |
| **Larger Real Dataset** | Train on real course data from platforms like Coursera |
| **Cloud Deployment** | Deploy on AWS/Azure/GCP with a production WSGI server |
| **Real-time Updates** | Add new courses and retrain automatically |
| **Feedback Loop** | Learn from student ratings of recommended courses |
| **Multi-language Support** | Support courses and students from different languages |

---

## 15. Demo Input Examples

Try these sample inputs to test the system:

### Example 1: Data Scientist
```
Interests: Data Science
Skills: Python, Machine Learning, SQL
Difficulty: Intermediate
Goal: Become a Data Scientist
```

### Example 2: Software Engineer
```
Interests: Web Development
Skills: JavaScript, HTML/CSS
Difficulty: Beginner
Goal: Become a Software Developer
```

### Example 3: Cybersecurity Expert
```
Interests: Cybersecurity
Skills: Python, Networking
Difficulty: Intermediate
Goal: Become a Cybersecurity Expert
```

---

## 16. Troubleshooting

### "Module not found: pandas"
```bash
pip install pandas
```

### "Model file not found"
```bash
python train_model.py
```

### "Port 5000 already in use"
```bash
python app.py --port 5001
```
or kill the existing process.

### Database issues
Delete `database/edurecommend.db` and restart — it will be recreated automatically.

---

## 17. Final Report

### Project Name
**EduRecommend AI**

### Problem
Students struggle to find online courses that match their unique interests, skills, and career goals. Generic course lists don't personalize the learning experience.

### Solution
An intelligent web application that creates a personalized student profile and compares it against 200 courses using TF-IDF vectorization and Cosine Similarity to recommend the top 5 most relevant courses.

### AI Used
- **TF-IDF** vectorization
- **Cosine Similarity**
- **Content-Based Recommendation System**

### Technologies
- Python
- Flask
- SQLite
- HTML/CSS/JavaScript
- pandas
- scikit-learn

### Dataset
200 synthetic demo courses across 16 categories, created specifically for this class project. Each course includes name, category, description, skills, difficulty, duration, and rating.

### How It Works
```
Student Input
    ↓
Create Student Profile
    ↓
TF-IDF Vectorization
    ↓
Cosine Similarity
    ↓
Rank Courses
    ↓
Top 5 Recommendations
```

### Future Scope
The system can be significantly enhanced with collaborative filtering (learning from user behavior), deep learning models (better semantic understanding), user accounts with history tracking, larger real-world datasets, and cloud deployment for scalability.

---

## 18. Presentation Tips for IBM Training Class

1. **Start with the problem** — Students can't find the right courses
2. **Show the homepage** — Explain the student input form
3. **Demonstrate a recommendation** — Use the Data Science example
4. **Explain the AI** — Show the TF-IDF + Cosine Similarity flow
5. **Show the Course Explorer** — Demonstrate search and filtering
6. **Discuss the evaluation** — Be honest about what we can and can't measure
7. **Future ideas** — Collaborative filtering, deep learning, real datasets

---

Made with ❤️ for the IBM Training Class Project