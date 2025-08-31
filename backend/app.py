# app.py
import json
from flask import Flask, jsonify, request
from flask_cors import CORS
import sqlite3

app = Flask(__name__)
CORS(app) # This allows requests from your frontend

# Database Setup
DB_FILE = "database.db"

def init_db():
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    # Using a single table for a simple JSON-like structure
    c.execute('''
        CREATE TABLE IF NOT EXISTS profile (
            id INTEGER PRIMARY KEY,
            data TEXT
        )
    ''')
    conn.commit()
    conn.close()

def seed_db():
    """Seeds the database with sample profile data."""
    # This is where you would put your OWN personal information
    profile_data = {
        "name": "Rohan Kapila",
        "email": "2803rohan@gmail.com",
        "education": [
            {
                "degree": "Btech Computer Science",
                "university": "Manipal University Jaipur",
                "year": 2022
            }
        ],
        "skills": ["Python", "Flask", "JavaScript", "HTML", "CSS", "SQL", "Git"],
        "projects": [
            
            {
                "title": "Sentiment Analysis",
                "description":"A Flask-based sentiment analysis web application that predicts movie review sentiments using machine learning, containerized with Docker.",
                "links": {"github": "https://github.com/rohan4378/SentimentAnalysis"}
            }
        ],
        "work": [
            {
                "company": "Burst Engagement Pvt. Ltd.",
                "position": "Intern",
                "years": "2025(May-July)"
            }
        ],
        "links": {
            "github": "https://github.com/rohan4378",
            "linkedin": "https://www.linkedin.com/in/rohan-kapila-a8a19b258/",
        }
    }

    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    # Check if a profile already exists to avoid duplicates
    c.execute('SELECT COUNT(*) FROM profile')
    if c.fetchone()[0] == 0:
        c.execute("INSERT INTO profile (data) VALUES (?)", (json.dumps(profile_data),))
        conn.commit()
    conn.close()

# The database is initialized and seeded as soon as the application starts.
# This ensures the table exists before any requests are handled.
init_db()
seed_db()

# ---- API Endpoints ----

@app.route('/health', methods=['GET'])
def health_check():
    """Returns a 200 OK for liveness checks."""
    return "", 200

@app.route('/profile', methods=['GET'])
def get_profile():
    """Retrieves the full profile."""
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute('SELECT data FROM profile LIMIT 1')
    profile_data = c.fetchone()
    conn.close()
    if profile_data:
        return jsonify(json.loads(profile_data[0]))
    return jsonify({"error": "Profile not found"}), 404

@app.route('/profile', methods=['POST'])
def create_profile():
    """Creates a new profile (if one doesn't exist)."""
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute('SELECT COUNT(*) FROM profile')
    if c.fetchone()[0] > 0:
        conn.close()
        return jsonify({"error": "Profile already exists"}), 409
    
    data = request.json
    c.execute("INSERT INTO profile (data) VALUES (?)", (json.dumps(data),))
    conn.commit()
    conn.close()
    return jsonify({"message": "Profile created successfully"}), 201

@app.route('/profile', methods=['PUT'])
def update_profile():
    """Updates the existing profile."""
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    data = request.json
    c.execute("UPDATE profile SET data = ? WHERE id = 1", (json.dumps(data),))
    conn.commit()
    conn.close()
    return jsonify({"message": "Profile updated successfully"})

@app.route('/profile', methods=['DELETE'])



def delete_profile():
    """Deletes the existing profile."""
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute("DELETE FROM profile")
    conn.commit()
    conn.close()
    return jsonify({"message": "Profile deleted successfully"})

@app.route('/projects', methods=['GET'])
def get_projects():
    """Returns all projects or filters by skill."""
    skill = request.args.get('skill')
    
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute('SELECT data FROM profile LIMIT 1')
    profile_data = c.fetchone()
    conn.close()
    
    if not profile_data:
        return jsonify({"error": "Profile not found"}), 404
        
    profile_json = json.loads(profile_data[0])
    projects = profile_json.get("projects", [])
    
    if skill:
        # Filter projects where at least one project's skill is in the profile's skill list
        filtered_projects = [
            p for p in projects if skill.lower() in [s.lower() for s in profile_json.get("skills", [])]
        ]
        return jsonify(filtered_projects)
    
    return jsonify(projects)

@app.route('/search', methods=['GET'])
def search():
    """Searches for a query string in profile data."""
    query_string = request.args.get('q', '').lower()
    
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute('SELECT data FROM profile LIMIT 1')
    profile_data = c.fetchone()
    conn.close()
    
    if not profile_data:
        return jsonify({"error": "Profile not found"}), 404
        
    profile_json = json.loads(profile_data[0])
        
    results = {
        "projects": [],
        "education": [],
        "work": []
    }
    
    # Simple search logic across different sections
    if query_string:
        if "projects" in profile_json:
            for p in profile_json["projects"]:
                if query_string in p.get("title", "").lower() or query_string in p.get("description", "").lower():
                    results["projects"].append(p)

        if "education" in profile_json:
            for e in profile_json["education"]:
                if query_string in e.get("degree", "").lower() or query_string in e.get("university", "").lower():
                    results["education"].append(e)

        if "work" in profile_json:
            for w in profile_json["work"]:
                if query_string in w.get("company", "").lower() or query_string in w.get("position", "").lower():
                    results["work"].append(w)

    return jsonify(results)

if __name__ == '__main__':
    app.run(debug=True)