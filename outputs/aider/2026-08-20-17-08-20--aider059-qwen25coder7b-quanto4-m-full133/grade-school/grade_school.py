class School:
    def __init__(self):
        self._students = {}

    def add_student(self, name, grade):
        if name in self._students.values():
            raise ValueError("Student already exists")
        if grade not in self._students:
            self._students[grade] = []
        if name not in self._students[grade]:
            self._students[grade].append(name)
            self._students[grade].sort()

    def roster(self):
        all_students = []
        for grade in sorted(self._students.keys()):
            all_students.extend(self._students[grade])
        return all_students

    def grade(self, grade_number):
        return self._students.get(grade_number, [])

    def added(self):
        return self._students
