number_type(N) :- N>0, write('Positive').
number_type(N) :- N<0, write('Negative').
number_type(0) :- write('Zero').
