% Student - Teacher - Subject Code Database
teaches(teacher1, sub101).
teaches(teacher2, sub102).
teaches(teacher3, sub103).

student(ravi, sub101).
student(priya, sub102).
student(rahul, sub103).
student(anitha, sub101).

% Rule to find the teacher of a student's subject
teacher_of_student(Student, Teacher) :-
    student(Student, Subject),
    teaches(Teacher, Subject).
