from school import School 
from person import Student,Teacher
from subject import Subject
from classroom import ClassRoom

school=School("KochuPora High School","Dhaka")

#adding classrooms
eight=ClassRoom("Eight")
nine=ClassRoom("Nine")
ten=ClassRoom("Ten")

school.add_classroom(eight)
school.add_classroom(nine)
school.add_classroom(ten)

#adding student

alice=Student("Alice",eight)
bob=Student("Bob",nine)
petya=Student("Petya",ten)
jhon=Student("Jhon",ten)

school.student_admission(alice)
school.student_admission(bob)
school.student_admission(petya)
school.student_admission(jhon)

#adding teachers

arman=Teacher("Arman HN")
zihad=Teacher("Zihad RM")
sagib=Teacher("Sagib Khan")

#adding subjects 
bangla=Subject("Bangla",sagib)
chemistry=Subject("Chemistry",arman)
physics=Subject("Physics",zihad)
math=Subject("Math",sagib)
ict=Subject("ICT",arman)
science=Subject("science",zihad)

eight.add_subject(science)
eight.add_subject(bangla)
eight.add_subject(ict)


nine.add_subject(physics)
nine.add_subject(chemistry)
nine.add_subject(math)

ten.add_subject(physics)
ten.add_subject(chemistry)
ten.add_subject(math)
ten.add_subject(ict)

eight.take_semester_final_exam()
print("____________Welcome To Kochupora HighSchool_________")
print(school)











