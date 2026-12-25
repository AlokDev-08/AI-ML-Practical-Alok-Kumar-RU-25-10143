% Name : Alok Kumar
% ERP : RU-25-10143
% N-Queens using backtracking
queens(N, Qs) :- numlist(1, N, Cols), place(Cols, [], Qs).

place([], Qs, Qs).
place(Cols, Placed, Qs) :-
    select(Q, Cols, Rest),
    safe(Q, Placed, 1),
    place(Rest, [Q|Placed], Qs).

safe(_, [], _).
safe(Q, [H|T], D) :- abs(Q - H) =\= D, D1 is D + 1, safe(Q, T, D1).

board(N, Qs) :- forall(member(Q, Qs),
    (forall(between(1, N, C), (C =:= Q -> format("Q ") ; format(". "))), format("~n"))).

main :- queens(8, Qs), !, format("Solution: ~w~n", [Qs]), board(8, Qs).

/** <examples>
?- main.
?- queens(4, Qs).
*/
