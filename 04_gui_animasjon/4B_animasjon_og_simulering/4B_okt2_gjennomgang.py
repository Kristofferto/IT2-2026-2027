# IT2 4B - simulering på rutenett, økt 2
# Eksamen V2024, oppgave 10: Conways Game of Life.

import random
import tkinter as tk


# 1. Problemet

# Fra eksamen: et rutenett med celler som er levende eller døde.
#   - En levende celle med færre enn to levende naboer dør.
#   - En levende celle med to eller tre levende naboer lever videre.
#   - En levende celle med flere enn tre levende naboer dør.
#   - En død celle med akkurat tre levende naboer blir levende.
# Alle cellene skal oppdateres samlet.
#
# Les situasjonen og finn klassene før du koder: hvilke ting finnes, hva
# vet de, og hva kan de? Her er det en celle og et brett med celler.


# 2. Klassediagrammet
#
#   +-----------------------------+            +----------------------------------+
#   |            Celle            | *        1 |              Brett               |
#   +-----------------------------+------------◆----------------------------------+
#   | - levende: bool             |            | - rader: int                     |
#   +-----------------------------+            | - kolonner: int                  |
#   | + farge(): str              |            | - celler: list                   |
#   +-----------------------------+            +----------------------------------+
#                                              | + antall_naboer(rad, kol): int   |
#                                              | + neste_generasjon()             |
#                                              | + tell_levende(): int            |
#                                              +----------------------------------+
#
# Komposisjon: brettet lager cellene, og cellene finnes bare på brettet.


# 3. Cellen


class Celle:
    """Én celle i Game of Life. Den er levende eller død."""

    def __init__(self, levende=False):
        self.levende = levende

    def farge(self):
        if self.levende:
            return 'black'
        return 'white'


# 4. Brettet


class Brett:
    """Et rutenett med celler, som kan gå fra én generasjon til den neste."""

    def __init__(self, rader, kolonner, sjanse=1 / 3):
        self.rader = rader
        self.kolonner = kolonner
        self.celler = []
        for rad in range(rader):
            rekke = []
            for kol in range(kolonner):
                rekke.append(Celle(random.random() < sjanse))
            self.celler.append(rekke)

    # 5. Naboene
    def antall_naboer(self, rad, kol):
        """Teller levende celler blant de åtte rundt (rad, kol)."""
        antall = 0
        for dr in [-1, 0, 1]:
            for dk in [-1, 0, 1]:
                if dr == 0 and dk == 0:
                    continue  # cella selv er ikke en nabo
                r = rad + dr
                k = kol + dk
                if 0 <= r < self.rader and 0 <= k < self.kolonner:
                    if self.celler[r][k].levende:
                        antall += 1
        return antall

    # 6. Neste generasjon, samlet
    def neste_generasjon(self):
        # Først: regn ut den nye tilstanden for alle cellene
        ny = []
        for rad in range(self.rader):
            rekke = []
            for kol in range(self.kolonner):
                naboer = self.antall_naboer(rad, kol)
                if self.celler[rad][kol].levende:
                    rekke.append(naboer == 2 or naboer == 3)
                else:
                    rekke.append(naboer == 3)
            ny.append(rekke)
        # Så: endre alle på en gang
        for rad in range(self.rader):
            for kol in range(self.kolonner):
                self.celler[rad][kol].levende = ny[rad][kol]

    def tell_levende(self):
        antall = 0
        for rekke in self.celler:
            for celle in rekke:
                if celle.levende:
                    antall += 1
        return antall


# Seksjon 5: dr og dk går fra -1 til 1, så de to løkkene besøker de ni
# rutene rundt og med cella. Kanten sjekkes før vi bruker indeksen.
# Uten sjekken gir rad -1 den nederste raden, uten feilmelding. Det er en
# feil som er vanskelig å se.
#
# Seksjon 6: hvorfor ikke endre cellene med en gang? Da teller cellene som
# kommer etter, med naboer som allerede har fått ny tilstand. Eksamen sier
# «alle cellene skal oppdateres samlet» nettopp av den grunnen.
#
#   FUNCTION nesteGenerasjon()
#       FOR hver celle
#           SET naboer TO antallNaboer(celle)
#           IF celle er levende
#               SET ny TO naboer EQUAL TO 2 OR naboer EQUAL TO 3
#           ELSE
#               SET ny TO naboer EQUAL TO 3
#           ENDIF
#           husk ny for cella
#       ENDFOR
#       FOR hver celle
#           SET cellens tilstand TO den nye
#       ENDFOR
#   ENDFUNCTION


# 7. Testprogram uten grafikk

# Eksempel 1 fra eksamen: tre levende på rad veksler mellom vannrett og loddrett.
brett = Brett(5, 5, sjanse=0)
for kol in [1, 2, 3]:
    brett.celler[2][kol].levende = True

brett.neste_generasjon()
assert brett.celler[1][2].levende and brett.celler[3][2].levende
assert not brett.celler[2][1].levende
assert brett.tell_levende() == 3

brett.neste_generasjon()
assert brett.celler[2][1].levende and brett.celler[2][3].levende
print('Blinkeren virker')

# Test logikken før du tegner. En feil i reglene er mye lettere å finne
# med assert på et brett på 5 × 5 enn ved å stirre på 1600 celler som blinker.


# 8. Tegne og animere

STR = 12

vindu = tk.Tk()
vindu.title('Game of Life')
brett = Brett(40, 50)
lerret = tk.Canvas(vindu, width=50 * STR, height=40 * STR + 25, bg='white')
lerret.pack()
generasjon = 0


def tegn():
    lerret.delete('all')
    for rad in range(brett.rader):
        for kol in range(brett.kolonner):
            x = kol * STR
            y = rad * STR
            farge = brett.celler[rad][kol].farge()
            lerret.create_rectangle(x, y, x + STR, y + STR, fill=farge, outline='lightgray')
    tekst = f'Generasjon {generasjon}   Levende: {brett.tell_levende()}'
    lerret.create_text(10, 40 * STR + 12, text=tekst, anchor='w')


def oppdater():
    global generasjon
    brett.neste_generasjon()
    generasjon += 1
    tegn()
    vindu.after(150, oppdater)


# 9. Klikk på en celle (eksamen V2024, oppgave 10b)


def klikk(hendelse):
    kol = hendelse.x // STR
    rad = hendelse.y // STR
    if rad < brett.rader and kol < brett.kolonner:
        celle = brett.celler[rad][kol]
        celle.levende = not celle.levende
        tegn()


lerret.bind('<Button-1>', klikk)
tegn()
oppdater()
vindu.mainloop()

# Seksjon 8: brettet vet ingenting om tkinter. tegn() leser brettet og tegner det.
# Logikken og grafikken er skilt, så testene i seksjon 7 virker uten vindu.
#
# Seksjon 9: lerret.bind kobler et klikk til funksjonen klikk. Hendelsen har
# x og y i piksler. Heltallsdivisjon med STR gir kolonnen og raden.
# not snur True til False og omvendt. Taster og klikk får en hel økt i uke 51.
