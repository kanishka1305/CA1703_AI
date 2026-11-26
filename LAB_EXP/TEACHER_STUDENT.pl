% STUDENT - TEACHER - SUBJECT CODE DATABASE

% 1. Student and Subject
student(ravi, sub101).
student(priya, sub102).
student(rahul, sub103).
student(anitha, sub101).

% 2. Teacher and Subject
teacher(teacher1, sub101).
teacher(teacher2, sub102).
teacher(teacher3, sub103).

% 3. Find teacher of a student
teacher_of_student(Student, Teacher) :-
    student(Student, Subject),
    teacher(Teacher, Subject).

% 4. Find students of a teacher
students_of_teacher(Teacher, Student) :-
    teacher(Teacher, Subject),
    student(Student, Subject).
