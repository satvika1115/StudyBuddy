# schedule.py

from datetime import datetime, date

def generate_schedule(subjects):
    """
    Generate a simple study schedule for all subjects.
    Each subject will have units divided evenly across the days remaining until the exam.
    
    Input:
    subjects = [
        {'name': 'Math', 'total_units': 5, 'exam_date': '2025-09-08'},
        ...
    ]
    
    Output:
    [
        {'subject': 'Math', 'date': '1 unit(s) per day for 5 days'},
        ...
    ]
    """
    today = date.today()
    schedule = []

    for s in subjects:
        # Convert exam_date string to a date object
        exam_date = datetime.fromisoformat(s['exam_date']).date()

        # Calculate days left until exam
        days_left = (exam_date - today).days
        if days_left <= 0:
            days_left = 1  # avoid division by zero or past dates

        # Calculate units per day (at least 1)
        units_per_day = max(1, s['total_units'] // days_left)

        # Append schedule info
        schedule.append({
            'subject': s['name'],
            'date': f"{units_per_day} unit(s) per day for {days_left} day(s)"
        })

    return schedule
