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
    forall(enrolled(S, ai), format("~w studies AI~n", [S])),
    forall(student_of(amit, F), format("Amit is taught by ~w~n", [F])).

/** <examples>
?- main.
?- student_of(amit, F).
*/
