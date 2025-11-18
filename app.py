from flask import Flask, render_template, jsonify, request
from datetime import date
import json

app = Flask(__name__)

students = [
    {"id": 1, "name": "Rahul Sharma", "roll_no": "001", "class": "10A"},
    {"id": 2, "name": "Priya Singh", "roll_no": "002", "class": "10A"},
    {"id": 3, "name": "Aman Verma", "roll_no": "003", "class": "10B"}
]

attendance = []  

def get_next_id():
    return max([s['id'] for s in students], default=0) + 1

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/students')
def get_students():
    return jsonify(students)

@app.route('/students/add', methods=['POST'])
def add_student():
    data = request.json
    new_student = {
        "id": get_next_id(),
        "name": data['name'],
        "roll_no": data['roll_no'],
        "class": data['class']
    }
    students.append(new_student)
    return jsonify(new_student)

@app.route('/attendance/<date_str>')
def get_attendance(date_str):
    records = [a for a in attendance if a['date'] == date_str]
    return jsonify(records)

@app.route('/attendance/mark', methods=['POST'])
def mark_attendance():
    data = request.json
    student_id = data['student_id']
    date_str = data['date']
    status = data['status']

   
    global attendance
    attendance = [a for a in attendance if not (a['student_id'] == student_id and a['date'] == date_str)]
    
    
    attendance.append({"student_id": student_id, "date": date_str, "status": status})
    return jsonify({"success": True})

@app.route('/stats')
def get_stats():
    today = date.today().isoformat()
    today_records = [a for a in attendance if a['date'] == today]
    
    present_today = len([a for a in today_records if a['status'] == 'present'])
    absent_today = len(students) - present_today
    
    total_records = len(attendance)
    present_all = len([a for a in attendance if a['status'] == 'present'])
    avg_attendance = round((present_all / total_records * 100), 1) if total_records > 0 else 0

    return jsonify({
        "total_students": len(students),
        "avg_attendance": avg_attendance,
        "present_today": present_today,
        "absent_today": absent_today
    })

if __name__ == '__main__':
    app.run(debug=True)