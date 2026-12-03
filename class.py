class student:
    def __init__(self, student_id, name):
        self._student_id = student_id
        self._name = name

    @property
    def student_id(self):
        return self._student_id

    @property
    def name(self):
        return self._name

class assignment:
    def __init__(self, assignment_id, title, max_score):
        self._assignment_id = assignment_id
        self._title = title
        self._max_score = max_score
        self._scores = {}

    @property
    def assigment_id(self):
        return self._assignment_id

    @property
    def title(self):
        return self._title

    @property
    def max_score(self):
        return self._max_score

    def add_score(self, student, score):
        if score < 0 or score > self._max_score:
            raise ValueError("score out of range")
        if student.student_id in self._scores:
            raise ValueError("student already submitted this assignment")
        self._scores[student.student_id] = score

    def has_submitted(self, student):
        return student.student_id in self._scores

    def get_score(self, student):
        return self._scores[student.student_id]

class classroom:
    def __int__(self):
        self._students = {}
        self._assignments = {}

    def register_student(self, student_id, name):
        if student_id in self._students:
            raise ValueError("student ID already exist")
        self._students[student_id] = student(student_id, name)

    def create_assignment(self, assignment_id, title, max_score):
        if assignment_id in self._assignments:
            raise ValueError("assignment ID already exist")
        self._assignments[assignment_id] = assignment(assignment_id, title, max_score)

    def record_score(self, assignment_id, student_id, score):
        if assignment_id not in self._assignments:
            raise ValueError("assignment not found")
        if student_id not in self._students:
            raise ValueError("student is not registered")
        self._assignments[assignment_id].add_score(self._students[student_id], score)

    def list_not_submitted(self, assignment_id):
        if assignment_id not in self._assignments:
            raise ValueError("assignment not found")
        assignment = self._assignments[assignment_id]
        return [s for s in self._students.values() if not assignment.has_submitted(s)]

    def total_score(self, student_id):
        if student_id not in self._students:
            raise ValueError("student is not registered")
        student = self._students[student_id]
        return sum(a.get_score(student) for a in self._assignments.values()
                   if a.has_submitted(student))