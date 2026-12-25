% Name : Alok Kumar
% ERP : RU-25-10143
% Arithmetic, factorial and Fibonacci using recursion
arithmetic(A, B) :-
    S is A + B, D is A - B, P is A * B, Q is A / B, R is A mod B,
    format("Sum=~w Diff=~w Product=~w Quotient=~w Mod=~w~n", [S, D, P, Q, R]).

factorial(0, 1).
factorial(N, F) :- N > 0, M is N - 1, factorial(M, G), F is N * G.

fib(0, 0).
fib(1, 1).
fib(N, F) :- N > 1, A is N-1, B is N-2, fib(A, X), fib(B, Y), F is X + Y.

series(N) :- Last is N - 1, forall(between(0, Last, I), (fib(I, F), format("~w ", [F]))), format("~n").

main :- arithmetic(17, 5), factorial(5, F), format("Factorial of 5 = ~w~n", [F]),
        format("Fibonacci: "), series(10).

/** <examples>
?- main.
?- factorial(5, F).
?- series(10).
*/
