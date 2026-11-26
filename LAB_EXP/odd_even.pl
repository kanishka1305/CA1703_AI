even_odd(N) :- N mod 2 =:= 0, write('Even').
even_odd(N) :- N mod 2 =\= 0, write('Odd').
