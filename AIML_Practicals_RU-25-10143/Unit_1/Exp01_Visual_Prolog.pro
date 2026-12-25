% Name : Alok Kumar
% ERP : RU-25-10143
% Visual Prolog 5.x version
DOMAINS
    student, course = symbol

PREDICATES
    nondeterm enrolled(student, course)
    nondeterm show_ai

CLAUSES
    enrolled(amit, ai).
    enrolled(amit, dbms).
    enrolled(priya, ai).
    enrolled(rahul, os).

    show_ai :- enrolled(S, ai), write(S), nl, fail.
    show_ai.

GOAL
    write("Students enrolled in AI:"), nl, show_ai.
