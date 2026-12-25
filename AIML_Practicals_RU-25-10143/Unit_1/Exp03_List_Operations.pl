% Name : Alok Kumar
% ERP : RU-25-10143
% List operations: append, reverse, member, length
app([], L, L).
app([H|T], L, [H|R]) :- app(T, L, R).

rev([], []).
rev([H|T], R) :- rev(T, RT), app(RT, [H], R).

mem(X, [X|_]).
mem(X, [_|T]) :- mem(X, T).

len([], 0).
len([_|T], N) :- len(T, M), N is M + 1.

main :- app([1,2,3], [4,5], L), format("Append: ~w~n", [L]),
        rev(L, R), format("Reverse: ~w~n", [R]),
        (mem(3, L) -> write('3 found') ; write('3 not found')), nl,
        len(L, N), format("Length: ~w~n", [N]).
