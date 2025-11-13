import pandas as pd
import random
from datetime import datetime, timedelta

# Configuration
NUM_STUDENTS = 120
GRADES = [6, 7, 8, 9, 10]
CLASSES = ['A', 'B', 'C', 'D']
REGIONS = ['East', 'West', 'North', 'South', 'Central']

# Indian first names pool
FIRST_NAMES = [
    'Aarav', 'Vivaan', 'Aditya', 'Vihaan', 'Arjun', 'Sai', 'Arnav', 'Ayaan', 'Krishna', 'Ishaan',
    'Shaurya', 'Atharva', 'Advik', 'Pranav', 'Reyansh', 'Kabir', 'Aarush', 'Advait', 'Dhruv', 'Rudra',
    'Diya', 'Ananya', 'Aadhya', 'Saanvi', 'Kiara', 'Anika', 'Pari', 'Angel', 'Navya', 'Myra',
    'Sara', 'Ira', 'Priva', 'Riya', 'Anaya', 'Meera', 'Aisha', 'Zoya', 'Kavya', 'Nisha',
    'Rohan', 'Karan', 'Rahul', 'Amit', 'Vikram', 'Raj', 'Kunal', 'Nikhil', 'Varun', 'Siddharth',
    'Priya', 'Neha', 'Pooja', 'Anjali', 'Shreya', 'Divya', 'Sakshi', 'Tanvi', 'Ishita', 'Simran'
]

LAST_NAMES = [
    'Singh', 'Kumar', 'Sharma', 'Patel', 'Gupta', 'Reddy', 'Nair', 'Rao', 'Iyer', 'Verma',
    'Mehta', 'Khan', 'Das', 'Joshi', 'Desai', 'Pandey', 'Agarwal', 'Malhotra', 'Kapoor', 'Chopra',
    'Bhat', 'Kulkarni', 'Jain', 'Sinha', 'Saxena', 'Mishra', 'Menon', 'Pillai', 'Chowdhury', 'Banerjee'
]

QUIZ_TITLES = [
    'Math Algebra', 'Geometry Angles', 'Trigonometry Basics', 'Calculus Intro', 'Statistics Foundation',
    'Science Cells', 'Physics Motion', 'Chemistry Elements', 'Biology Ecosystems', 'Astronomy Basics',
    'History Empires', 'Geography Maps', 'Civics Constitution', 'Economics Markets', 'World Wars',
    'English Grammar', 'Literature Analysis', 'Poetry Interpretation', 'Essay Writing', 'Reading Comprehension',
    'Computer Programming', 'Data Structures', 'Web Development', 'Database Basics', 'AI Fundamentals'
]

# Date helpers
BASE_DATE = datetime(2025, 11, 12)

def random_past_date(days_back=30):
    delta = random.randint(1, days_back)
    return (BASE_DATE - timedelta(days=delta)).strftime('%Y-%m-%d')

def random_future_date(days_ahead=30):
    delta = random.randint(1, days_ahead)
    return (BASE_DATE + timedelta(days=delta)).strftime('%Y-%m-%d')

def random_homework_due_date():
    """Recent dates for homework due"""
    delta = random.randint(0, 10)
    return (BASE_DATE - timedelta(days=delta)).strftime('%Y-%m-%d')

# Generate students
students = []
for i in range(1, NUM_STUDENTS + 1):
    student_id = f"S{i:04d}"
    first_name = random.choice(FIRST_NAMES)
    last_name = random.choice(LAST_NAMES)
    name = f"{first_name} {last_name}"
    grade = random.choice(GRADES)
    cls = random.choice(CLASSES)
    region = random.choice(REGIONS)
    
    # 30% haven't submitted homework
    homework_submitted = random.random() > 0.3
    homework_due_date = random_homework_due_date()
    
    # 85% have quiz scores, 15% haven't taken quiz yet
    has_quiz_score = random.random() > 0.15
    quiz_score = random.randint(45, 100) if has_quiz_score else 0
    quiz_date = random_past_date(20) if has_quiz_score else ''
    
    # 60% have upcoming quizzes
    has_upcoming_quiz = random.random() > 0.4
    upcoming_quiz_title = random.choice(QUIZ_TITLES) if has_upcoming_quiz else ''
    upcoming_quiz_date = random_future_date(25) if has_upcoming_quiz else ''
    
    students.append({
        'student_id': student_id,
        'name': name,
        'grade': grade,
        'class': cls,
        'region': region,
        'homework_submitted': homework_submitted,
        'homework_due_date': homework_due_date,
        'quiz_score': quiz_score,
        'quiz_date': quiz_date,
        'upcoming_quiz_title': upcoming_quiz_title,
        'upcoming_quiz_date': upcoming_quiz_date
    })

# Create DataFrame and save
df = pd.DataFrame(students)
df.to_csv('students_extended.csv', index=False)
print(f"Generated {len(df)} student records")
print(f"\nSample statistics:")
print(f"- Homework not submitted: {len(df[df.homework_submitted == False])} students")
print(f"- Students with quiz scores: {len(df[df.quiz_score > 0])} students")
print(f"- Upcoming quizzes scheduled: {len(df[df.upcoming_quiz_date != ''])} students")
print(f"\nGrade distribution:")
print(df.grade.value_counts().sort_index())
print(f"\nRegion distribution:")
print(df.region.value_counts().sort_index())
