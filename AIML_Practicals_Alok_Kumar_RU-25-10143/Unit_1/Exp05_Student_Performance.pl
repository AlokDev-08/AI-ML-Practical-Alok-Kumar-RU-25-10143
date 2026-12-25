% Name : Alok Kumar
% ERP : RU-25-10143
% Student performance using rules
marks(amit, 88).
marks(priya, 95).
marks(rahul, 62).
marks(neha, 33).

result(S, topper) :- marks(S, M), M >= 80.
result(S, average) :- marks(S, M), M >= 40, M < 80.
result(S, fail) :- marks(S, M), M < 40.

main :- forall(result(S, R), format("~w: ~w~n", [S, R])).

/** <examples>
?- main.
?- result(Student, R).
*/
