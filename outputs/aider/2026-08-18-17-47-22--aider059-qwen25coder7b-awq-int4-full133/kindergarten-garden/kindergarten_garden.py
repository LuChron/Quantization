class Garden:
    PLANT_NAMES = {
        'G': 'Grass',
        'C': 'Clover',
        'R': 'Radishes',
        'V': 'Violets'
    }

    DEFAULT_STUDENTS = [
        'Alice', 'Bob', 'Charlie', 'David', 'Eve', 'Fred',
        'Ginny', 'Harriet', 'Ileana', 'Joseph', 'Kincaid', 'Larry'
    ]

    def __init__(self, diagram, students=None):
        self.diagram = diagram.split('\n')
        self.students = sorted(students) if students else self.DEFAULT_STUDENTS

    def plants(self, student_name):
        student_index = self.students.index(student_name)
        plants = []
        for row in self.diagram:
            plants.extend([self.PLANT_NAMES[p] for p in row[student_index * 2:(student_index + 1) * 2]])
        return plants
