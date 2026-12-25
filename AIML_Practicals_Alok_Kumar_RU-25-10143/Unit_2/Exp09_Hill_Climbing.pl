% Name : Alok Kumar
% ERP : RU-25-10143
% Hill Climbing: maximise f(X) = -(X-7)^2 + 50
f(X, Y) :- Y is -(X - 7) * (X - 7) + 50.

climb(X, Best) :-
    f(X, Y), L is X - 1, R is X + 1, f(L, YL), f(R, YR),
    (   YR > Y, YR >= YL -> climb(R, Best)
    ;   YL > Y -> climb(L, Best)
    ;   Best = X ).

main :- climb(0, X), f(X, Y), format("Maximum at X=~w, f(X)=~w~n", [X, Y]).

/** <examples>
?- main.
?- climb(0, X).
*/
