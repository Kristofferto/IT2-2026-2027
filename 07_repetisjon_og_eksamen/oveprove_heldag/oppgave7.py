# Oppgave 7 – Klasse (anbefalt tid 30 minutter)
#
# En strømmåler har målingene for ett døgn, én for hver time.
#
# +---------------------------+          +-------------------------------------+
# |          Maling           |          |             Strommaler              |
# +---------------------------+   0..*   +-------------------------------------+
# | - time: int               |----------| - malepunkt: str                    |
# | - kwh: float              |          | - malinger: list                    |
# +---------------------------+          +-------------------------------------+
# | + __str__(): str          |          | + registrer(maling: Maling)         |
# +---------------------------+          | + totalt(): float                   |
#                                        | + topptime(): Maling                |
#                                        | + kostnad(priser: list): float      |
#                                        +-------------------------------------+


# a) Lag klassen Maling. Konstruktøren skal kaste ValueError hvis time ikke er fra 0 til
#    23, eller hvis kwh er negativt. __str__ skal gi for eksempel: Kl. 07: 4.0 kWh

# b) Lag klassen Strommaler. malinger starter som en tom liste.

# c) registrer(maling) legger målingen til i lista. Finnes det allerede en måling for
#    samme time, skal metoden kaste ValueError i stedet.

# d) totalt() returnerer summen av alle målingene, og topptime() returnerer målingen med
#    høyest forbruk, eller None hvis det ikke er noen målinger. Bruk løkker, ikke sum()
#    eller max().

# e) kostnad(priser) får en liste med 24 priser i kr per kWh, én for hver time, og
#    returnerer hva døgnet kostet.


# f) Skriv et testprogram med assert og try/except som viser at klassene virker, også at
#    unntakene kastes.
