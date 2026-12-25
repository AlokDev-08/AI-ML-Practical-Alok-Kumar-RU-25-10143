% Name : Alok Kumar
% ERP : RU-25-10143
% Student-Course Knowledge Base
% facts: enrolled(Student, Course), teaches(Faculty, Course)
enrolled(amit, ai).
enrolled(amit, dbms).
enrolled(priya, ai).
enrolled(rahul, os).
teaches(dr_sharma, ai).
teaches(dr_verma, dbms).
teaches(dr_khan, os).

% rule (clause)
student_of(Student, Faculty) :- enrolled(Student, Course), teaches(Faculty, Course).

% goal
main :-
    forall(enrolled(S, ai), (write(S), write(' studies AI'), nl)),
    forall(student_of(amit, F), (write('Amit is taught by '), write(F), nl)).
