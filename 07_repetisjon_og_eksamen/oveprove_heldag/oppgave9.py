# Oppgave 9 – Simulering (anbefalt tid 40 minutter)
#
# En robotstøvsuger går rundt i et rom på 12 × 12 ruter. Hver rute har støv fra 0 til 3.
#
# - I hvert steg får hver rute ett nivå mer støv med sannsynligheten p, men aldri mer
#   enn 3.
# - Så flytter roboten seg til den naboruta over, under, til venstre eller til høyre
#   som har mest støv, og gjør den ren. Har ingen av naboene støv, går den til en
#   tilfeldig nabo.
# - Hvert flytt bruker én enhet batteri. Er batteriet tomt, står roboten stille.
# - Roboten starter oppe til venstre.
#
# +----------------------+        +-----------------------------------------+
# |         Rute         |        |               Simulering                |
# +----------------------+  0..*  +-----------------------------------------+
# | - stov: int          |--------| - rader: int                            |
# +----------------------+        | - kolonner: int                         |
# | + legg_til_stov()    |        | - p: float                              |
# | + rengjor()          |        | - rom: list                             |
# +----------------------+        | - robot: Robot                          |
#                                 +-----------------------------------------+
# +----------------------+   1    | + naboer(rad: int, kol: int): list      |
# |        Robot         |--------| + steg()                                |
# +----------------------+        | + totalt_stov(): int                    |
# | - rad: int           |        +-----------------------------------------+
# | - kol: int           |
# | - batteri: int       |
# +----------------------+
# | + flytt_til(rad, kol)|
# +----------------------+

import random
import tkinter as tk


# a) Lag klassene Rute og Robot. legg_til_stov() øker støvet med 1, men aldri over 3.
#    flytt_til(rad, kol) flytter roboten og trekker én fra batteriet.


# b) Lag klassen Simulering med et rutenett av Rute-objekter og en robot.
#    naboer(rad, kol) returnerer posisjonene over, under, til venstre og til høyre,
#    uten å gå utenfor rommet.


# c) steg() gjennomfører ett steg, og totalt_stov() summerer støvet i hele rommet.


# d) Skriv et testprogram med assert for logikken, uten grafikk. Bruk et rom på 3 × 3 og
#    p = 0, og legg støv i et par ruter selv.


# e) Tegn rommet med én farge per støvnivå og roboten som en sirkel, og vis batteriet og
#    det totale støvet øverst. Simuleringen skal stoppe og vise «Ferdig» når batteriet
#    er tomt.
#
# f) Et hakk over: et klikk på en rute søler masse støv der. Er batteriet tomt, får
#    roboten litt mer batteri og starter igjen.
#
# Grafikken står under if __name__ == '__main__':, slik at testprogrammet i d) kan
# kjøres uten vindu. Skriv grafikken inne i den.

STR = 30

if __name__ == '__main__':
    vindu = tk.Tk()
    vindu.title('Robotstøvsuger')
    lerret = tk.Canvas(vindu, width=12 * STR, height=12 * STR + 30, bg='white')
    lerret.pack()

    def oppdater():
        lerret.delete('all')
        # tegn rommet og roboten her
        vindu.after(100, oppdater)

    oppdater()
    vindu.mainloop()
