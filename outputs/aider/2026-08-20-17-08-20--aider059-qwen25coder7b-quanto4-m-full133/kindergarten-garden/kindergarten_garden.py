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
        index = self.students.index(student_name)
        plant_codes = (
            self.diagram[0][index * 2:(index + 1) * 2] +
            self.diagram[1][index * 2:(index + 1) * 2]
        )
        return [self.PLANT_NAMES[code] for code in plant_codes]
