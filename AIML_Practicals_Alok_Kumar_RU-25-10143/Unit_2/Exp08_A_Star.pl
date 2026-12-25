% Name : Alok Kumar
% ERP : RU-25-10143
% A* Search: f = g + h  (h is admissible)
edge(s, a, 1). edge(s, b, 4). edge(a, b, 2). edge(a, c, 5). edge(a, d, 12).
edge(b, c, 2). edge(c, d, 3).
h(s, 7). h(a, 6). h(b, 4). h(c, 2). h(d, 0).

astar(Start, Goal, Path, Cost) :-
    h(Start, H), search([H-(0-[Start])], Goal, [], Cost-R), reverse(R, Path).

search([_-(G-[Goal|T])|_], Goal, _, G-[Goal|T]) :- !.
search([_-(_-[N|_])|Open], Goal, Closed, R) :- member(N, Closed), !,
    search(Open, Goal, Closed, R).
search([_-(G-[N|T])|Open], Goal, Closed, R) :-
    findall(F-(G1-[M,N|T]),
            (edge(N, M, C), h(M, H), G1 is G + C, F is G1 + H), Children),
    append(Children, Open, All),
    keysort(All, Sorted),
    search(Sorted, Goal, [N|Closed], R).

main :- astar(s, d, P, C), format("Optimal path: ~w, cost: ~w~n", [P, C]).

/** <examples>
?- main.
?- astar(s, d, Path, Cost).
*/
