% Name : Alok Kumar
% ERP : RU-25-10143
% College timetable: class(Subject, Faculty, Room, Day, Time)
class(dsa, dr_rao, r101, monday, '09:00').
class(ai, dr_sharma, r102, monday, '11:00').
class(dbms, dr_verma, lab1, tuesday, '10:00').
class(os, dr_khan, r101, wednesday, '09:00').

faculty_of(Subject, F) :- class(Subject, F, _, _, _).
room_of(Subject, R) :- class(Subject, _, R, _, _).
subjects_in(Room, S) :- class(S, _, Room, _, _).

main :- faculty_of(ai, F), format("AI is taught by ~w~n", [F]),
        room_of(dbms, R), format("DBMS is held in ~w~n", [R]),
        findall(S, subjects_in(r101, S), L), format("Subjects in r101: ~w~n", [L]).

/** <examples>
?- main.
?- faculty_of(Subject, F).
*/
