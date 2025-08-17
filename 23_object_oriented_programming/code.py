class Student:
  def __init__(self, name, grades):
    self.name = name
    self.grades = grades
  
  def average(self):
    total = sum(self.grades)
    length = len(self.grades)
    return total / length

student = Student("Haneef", (100, 100, 93, 78, 90))
student2 = Student("Sufiyan", (100, 100, 100, 78, 65))
print(student.name)
print(student.grades)
print(student.average())
print(student2.name)
print(student2.grades)
print(student2.average())