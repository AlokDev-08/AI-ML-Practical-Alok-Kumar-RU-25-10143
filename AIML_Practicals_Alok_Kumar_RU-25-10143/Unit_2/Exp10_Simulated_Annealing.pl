% Name : Alok Kumar
% ERP : RU-25-10143
% Simulated Annealing compared with Hill Climbing
% Landscape with a local maximum at x=2 and a global maximum at x=8
value(0,1). value(1,4). value(2,6). value(3,4). value(4,3).
value(5,5). value(6,7). value(7,9). value(8,12). value(9,8). value(10,2).

neighbour(X, N) :- findall(M, (member(D, [-1,1]), M is X+D, value(M,_)), L), random_member(N, L).

hill(X, Best) :-
    value(X, V),
    findall(W-M, (member(D, [-1,1]), M is X+D, value(M, W), W > V), L),
    ( L = [] -> Best = X ; max_member(_-M2, L), hill(M2, Best) ).

anneal(_, T, Best, Result) :- T < 0.01, !, Result = Best.
anneal(X, T, Best, Result) :-
    neighbour(X, N), value(X, V), value(N, W), D is W - V,
    ( (D > 0 ; random(P), P < exp(D / T)) -> Next = N ; Next = X ),
    value(Next, VN), value(Best, VB),
    ( VN > VB -> NewBest = Next ; NewBest = Best ),
    T1 is T * 0.99,
    anneal(Next, T1, NewBest, Result).

main :- hill(0, H), value(H, VH), format("Hill Climbing: x=~w value=~w~n", [H, VH]),
        anneal(0, 10.0, 0, S), value(S, VS), format("Simulated Annealing: x=~w value=~w~n", [S, VS]).

/** <examples>
?- main.
*/
