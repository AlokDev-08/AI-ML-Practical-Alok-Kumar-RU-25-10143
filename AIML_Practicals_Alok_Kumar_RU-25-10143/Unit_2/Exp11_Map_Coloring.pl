% Name : Alok Kumar
% ERP : RU-25-10143
% Map Colouring as a CSP (Australia map), solved by backtracking
colour(red). colour(green). colour(blue).

solve([WA, NT, SA, Q, NSW, V, T]) :-
    colour(WA),
    colour(NT), NT \= WA,
    colour(SA), SA \= WA, SA \= NT,
    colour(Q), Q \= NT, Q \= SA,
    colour(NSW), NSW \= Q, NSW \= SA,
    colour(V), V \= NSW, V \= SA,
    colour(T).

main :- solve(S), !,
        forall(nth0(I, S, C), (nth0(I, [wa,nt,sa,q,nsw,v,t], R), format("~w = ~w~n", [R, C]))).

/** <examples>
?- main.
?- solve(S).
*/
