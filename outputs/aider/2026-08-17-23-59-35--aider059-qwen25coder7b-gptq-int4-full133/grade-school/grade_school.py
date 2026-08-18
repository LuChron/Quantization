class School:
    def __init__(self):
        self._students = []

    def add_student(self, name, grade):
        if any(student['name'] == name and student['grade'] == grade for student in self._students):
            raise ValueError(f"{name} is already in grade {grade}")
        self._students.append({'name': name, 'grade': grade})
        self._students.sort(key=lambda x: (x['grade'], x['name']))
        return True

    def roster(self):
        return [student['name'] for student in self._students]

    def grade(self, grade_number):
        return [student['name'] for student in self._students if student['grade'] == grade_number]

    def added(self):
        return [(student['grade'], student['name']) for student in self._students]
