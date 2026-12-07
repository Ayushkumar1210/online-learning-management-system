# Examination Module

class Examination:
    def __init__(self, exam_name, total_marks):
        self.exam_name = exam_name
        self.total_marks = total_marks

    def display_exam(self):
        print("Exam:", self.exam_name)
        print("Total Marks:", self.total_marks)
