# app.py

from flask_cors import CORS
from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from schedule import generate_schedule
from datetime import date

app = Flask(__name__)
CORS(app, origins=["http://127.0.0.1:5500"])  # Allow your frontend origin

# SQLite database
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///subjects.db'
db = SQLAlchemy(app)

# Database model
class Subject(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(80), unique=True, nullable=False)
    total_units = db.Column(db.Integer, nullable=False)
    exam_date = db.Column(db.Date, nullable=False)

# Create database tables
with app.app_context():
    db.create_all()

# Add a subject
@app.route('/add_subject', methods=['POST'])
def add_subject():
    try:
        data = request.json

        # Check if subject already exists
        existing = Subject.query.filter_by(name=data['name']).first()
        if existing:
            return jsonify({"status": "error", "message": f"Subject '{data['name']}' already exists"}), 400

        new_subject = Subject(
            name=data['name'],
            total_units=data['units'],
            exam_date=date.fromisoformat(data['exam_date'])
        )
        db.session.add(new_subject)
        db.session.commit()
        return jsonify({"status": "success", "message": f"Subject '{data['name']}' added successfully"})
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500

# Generate schedule
@app.route('/generate_schedule', methods=['GET'])
def get_schedule():
    try:
        subjects = Subject.query.all()
        subject_list = [{
            'name': s.name,
            'total_units': s.total_units,
            'exam_date': s.exam_date.isoformat()
        } for s in subjects]

        schedule = generate_schedule(subject_list)
        return jsonify({"status": "success", "schedule": schedule})
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True)
# app.py

from flask_cors import CORS
from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from schedule import generate_schedule
from datetime import date

app = Flask(__name__)
CORS(app, origins=["http://127.0.0.1:5500"])  # Allow your frontend origin

# SQLite database
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///subjects.db'
db = SQLAlchemy(app)

# Database model
class Subject(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(80), unique=True, nullable=False)
    total_units = db.Column(db.Integer, nullable=False)
    exam_date = db.Column(db.Date, nullable=False)

# Create database tables
with app.app_context():
    db.create_all()

# Add a subject
@app.route('/add_subject', methods=['POST'])
def add_subject():
    try:
        data = request.json

        # Check if subject already exists
        existing = Subject.query.filter_by(name=data['name']).first()
        if existing:
            return jsonify({"status": "error", "message": f"Subject '{data['name']}' already exists"}), 400

        new_subject = Subject(
            name=data['name'],
            total_units=data['units'],
            exam_date=date.fromisoformat(data['exam_date'])
        )
        db.session.add(new_subject)
        db.session.commit()
        return jsonify({"status": "success", "message": f"Subject '{data['name']}' added successfully"})
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500

# Generate schedule
@app.route('/generate_schedule', methods=['GET'])
def get_schedule():
    try:
        subjects = Subject.query.all()
        subject_list = [{
            'name': s.name,
            'total_units': s.total_units,
            'exam_date': s.exam_date.isoformat()
        } for s in subjects]

        schedule = generate_schedule(subject_list)
        return jsonify({"status": "success", "schedule": schedule})
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True)
