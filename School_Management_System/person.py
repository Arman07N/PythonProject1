import random
from school import School

class Person:
    def __init__(self,name):
        self.name=name
    

class Teacher(Person):
    def __init__(self, name):
        super().__init__(name)
    def evaluate_exam(self):
        return random.randint(1,100)
    
class Student(Person):
    def __init__(self, name,classroom):
        super().__init__(name)
        self.classroom=classroom
        self._id=None
        self.marks={}
        self.subject_grade={}
        self.grade=None
    
    def calculate_final_grade(self):
        sum=0.00
        for grade in self.subject_grade.values():
            point=School.grade_to_value(grade) 
            sum+=point
            if sum<=0.00:
             gpa=0.00
            else:
              gpa=sum/len(self.subject_grade)
              self.grade=School.value_to_grade(gpa)
    
    @property
    def id(self):
        return self._id
    
    @id.setter
    def id(self,value):
        self._id=value
