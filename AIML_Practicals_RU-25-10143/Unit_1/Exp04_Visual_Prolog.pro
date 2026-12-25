% Name : Alok Kumar
% ERP : RU-25-10143
% Visual Prolog 5.x version
DOMAINS
    subject, faculty, room = symbol

PREDICATES
    nondeterm class(subject, faculty, room)
    nondeterm show_all

CLAUSES
    class(dsa, dr_rao, r101).
    class(ai, dr_sharma, r102).
    class(dbms, dr_verma, lab1).
    class(os, dr_khan, r101).

    show_all :- class(S, F, R), write(S, " - ", F, " - ", R), nl, fail.
    show_all.

GOAL
    write("Timetable:"), nl, show_all.
