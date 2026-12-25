% Name : Alok Kumar
% ERP : RU-25-10143
% BFS shortest path (fewest edges)
edge(a, b). edge(a, c). edge(b, d). edge(c, e). edge(d, g). edge(e, f). edge(f, g).
link(X, Y) :- edge(X, Y) ; edge(Y, X).

bfs(Start, Goal, Path) :- bfs_q([[Start]], Goal, [Start], R), reverse(R, Path).

bfs_q([[Goal|T]|_], Goal, _, [Goal|T]) :- !.
bfs_q([[N|T]|Queue], Goal, Visited, Result) :-
    findall(M, (link(N, M), \+ member(M, Visited)), Next),
    findall([M,N|T], member(M, Next), Paths),
    append(Queue, Paths, NewQueue),
    append(Visited, Next, NewVisited),
    bfs_q(NewQueue, Goal, NewVisited, Result).

main :- bfs(a, g, P), format("Shortest path: ~w~n", [P]).

/** <examples>
?- main.
?- bfs(a, g, Path).
*/
