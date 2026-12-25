% Name : Alok Kumar
% ERP : RU-25-10143
% Greedy Best-First Search: expand the node with the smallest h
edge(s, a). edge(s, b). edge(a, c). edge(a, d). edge(b, e). edge(c, g). edge(d, g). edge(e, g).
h(s, 7). h(a, 5). h(b, 6). h(c, 4). h(d, 2). h(e, 3). h(g, 0).

greedy(Start, Goal, Path) :- h(Start, H), search([H-[Start]], Goal, [], R), reverse(R, Path).

search([_-[Goal|T]|_], Goal, _, [Goal|T]) :- !.
search([_-[N|T]|Open], Goal, Closed, R) :-
    findall(H-[M,N|T], (edge(N, M), \+ member(M, Closed), h(M, H)), Children),
    append(Children, Open, All),
    keysort(All, Sorted),
    search(Sorted, Goal, [N|Closed], R).

main :- greedy(s, g, P), format("Path: ~w~n", [P]).

/** <examples>
?- main.
?- greedy(s, g, Path).
*/
