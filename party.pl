woman(mia).
woman(jody).
woman(yolanda).

playsAirGuitar(jody).

party.

womanWhoPlaysAirGuitar(X) :-
    woman(X),
    playsAirGuitar(X).
