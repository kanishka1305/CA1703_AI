% Database with Name and Date of Birth

person(kanishka, 15/05/2002).
person(thenmozhi, 20/08/2003).
person(r, 10/12/2001).
person(anitha, 25/03/2004).
person(karthik, 05/07/2002).

% Rule to find DOB of a person
dob(Name, DOB) :-
    person(Name, DOB).
