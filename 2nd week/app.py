from flask import Flask, request, jsonify

app = Flask(__name__)

students = []

@app.route('/')
def home():
    return "Backend API Running Successfully"


@app.route('/students', methods=['GET'])
def get_students():
    return jsonify(students)


@app.route('/students', methods=['POST'])
def add_student():


    data = request.get_json()

    if 'name' not in data:
        return jsonify({
            "error": "Name is required"
        }), 400
    
    if 'roll' not in data:
        return jsonify({
            "error": "Roll number is required"
        }), 400


    student = {
        "id": len(students) + 1,
        "name": data['name'],
        "roll": data['roll']
    }

    students.append(student)

    return jsonify({
        "message": "Student added successfully",
        "student": student
    }), 201


@app.route('/students/<int:id>',
methods=['GET'])
def get_student(id):

    for student in students:
        if student['id']== id:
            return jsonify(student)
        
        return jsonify({
            "error":"Student not found"
        }), 404
    
@app.route('/students/<int:id>',
methods=['DELETE'])
def delete_student(id):
    for student in students:
        if student['id']==id:
            students.remove(student)

            return jsonify({
                "message": "Student deleted succesfully"
            })
        return jsonify({
            "error":"Student not found"
        }),404

    
if __name__ == '__main__':
    app.run(debug=True)