# 4 Grafikk, brukergrensesnitt og animasjon — oppsummering

Tegning med tkinter og bevegelse (uke 49), simulering på rutenett (uke 50), taster, klikk og knapper, og spill med klasser og kollisjon (uke 1).

Kapittelet bygger på klasser fra kapittel 2. Hver ting som beveger seg, er et objekt som vet hvor det er og kan tegne seg selv. Det er akkurat det simuleringsoppgaven på eksamen ber om.

Hvert tema har en typisk oppgave nederst. Prøv selv før du åpner løsningen. **På eksamen** viser hvilke eksamensoppgaver som tester temaet.

tkinter følger med Python, så du trenger ikke installere noe.

[Vindu](#1-vindu-og-canvas) ·
[Figurer](#2-figurer-farger-og-koordinater) ·
[Rutenett](#3-rutenett-med-to-løkker) ·
[Bevegelse](#4-bevegelse-med-after) ·
[Objekter](#5-objekter-som-tegner-seg-selv) ·
[Simulering](#6-simulering-på-rutenett) ·
[Feller](#7-fellene-som-tar-flest)

---

## 1. Vindu og Canvas

```python
import tkinter as tk

vindu = tk.Tk()
vindu.title('Min første tegning')

lerret = tk.Canvas(vindu, width=400, height=300, bg='white')
lerret.pack()

lerret.create_rectangle(50, 50, 150, 100, fill='steelblue')

vindu.mainloop()
```

`tk.Tk()` lager vinduet. Et **Canvas** er et lerret du kan tegne på. `pack()` legger lerretet inn i vinduet.

`mainloop()` står **alltid sist**. Den holder vinduet åpent og venter på at noe skal skje. Kode under `mainloop()` kjører først når vinduet lukkes.

---

## 2. Figurer, farger og koordinater

```python
lerret.create_rectangle(x1, y1, x2, y2, fill='green')   # øvre venstre og nedre høyre hjørne
lerret.create_oval(x1, y1, x2, y2, fill='red')          # sirkel eller ellipse inne i den boksen
lerret.create_line(x1, y1, x2, y2, width=3)
lerret.create_text(x, y, text='Hei', font=('Arial', 20))
```

**Origo er øverst til venstre.** x øker mot høyre, og **y øker nedover**. Det er motsatt av matematikken.

En sirkel med sentrum `(x, y)` og radius `r` tegnes med `create_oval(x - r, y - r, x + r, y + r)`.

Fargene kan skrives som navn, `'red'`, eller som kode, `'#2E8B57'`.

### Oppgave

Tegn et trafikklys: en svart boks med tre sirkler over hverandre, rød, gul og grønn.

<details><summary>Løsning</summary>

```python
import tkinter as tk

vindu = tk.Tk()
lerret = tk.Canvas(vindu, width=200, height=360, bg='white')
lerret.pack()

lerret.create_rectangle(50, 20, 150, 340, fill='black')
farger = ['red', 'yellow', 'green']
for i in range(3):
    y = 70 + i * 100
    lerret.create_oval(100 - 40, y - 40, 100 + 40, y + 40, fill=farger[i])

vindu.mainloop()
```

Sentrene står 100 piksler fra hverandre. Med en løkke slipper du å skrive tre nesten like linjer.

</details>

---

## 3. Rutenett med to løkker

```python
STR = 20  # størrelsen på én rute i piksler

for rad in range(10):
    for kol in range(15):
        x = kol * STR
        y = rad * STR
        lerret.create_rectangle(x, y, x + STR, y + STR, fill='lightgreen', outline='gray')
```

Den ytre løkka går gjennom radene, den indre gjennom kolonnene. Kolonnen gir **x**, raden gir **y**. Det er lett å bytte om.

```
FOR hver rad fra 0 til antall rader - 1
    FOR hver kolonne fra 0 til antall kolonner - 1
        SET x TO kolonne * STR
        SET y TO rad * STR
        tegn en rute i (x, y)
    ENDFOR
ENDFOR
```

**På eksamen:** simuleringene V2024 oppgave 10 (Game of Life) og V2025 oppgave 9 (skogbrann) er rutenett med celler som har en tilstand.

### Oppgave

Tegn et sjakkbrett med 8 × 8 ruter, annenhver svart og hvit.

<details><summary>Løsning</summary>

```python
import tkinter as tk

STR = 50

vindu = tk.Tk()
lerret = tk.Canvas(vindu, width=8 * STR, height=8 * STR)
lerret.pack()

for rad in range(8):
    for kol in range(8):
        if (rad + kol) % 2 == 0:
            farge = 'white'
        else:
            farge = 'black'
        x = kol * STR
        y = rad * STR
        lerret.create_rectangle(x, y, x + STR, y + STR, fill=farge)

vindu.mainloop()
```

`(rad + kol) % 2` bytter mellom 0 og 1 for hver rute, også når en ny rad starter.

</details>

---

## 4. Bevegelse med `after`

```python
x = 0


def oppdater():
    global x
    x += 3
    lerret.delete('all')                        # visk ut alt
    lerret.create_oval(x, 100, x + 30, 130, fill='red')
    vindu.after(20, oppdater)                   # kjør oppdater igjen om 20 ms


oppdater()
vindu.mainloop()
```

En animasjon er mange bilder etter hverandre. `after(20, oppdater)` ber tkinter kjøre funksjonen igjen om 20 millisekunder, altså 50 ganger i sekundet. Hver gang flytter vi figuren litt, visker ut og tegner på nytt.

**Bruk ikke `while True` eller `time.sleep`.** Da får `mainloop()` aldri tegnet vinduet, og programmet henger.

`global x` trengs fordi funksjonen endrer en variabel utenfor seg selv. I neste tema forsvinner `global`, fordi posisjonen ligger i et objekt.

```
FUNCTION oppdater()
    flytt alle objektene
    visk ut lerretet
    tegn alle objektene
    CALL oppdater() igjen om 20 ms
ENDFUNCTION
```

---

## 5. Objekter som tegner seg selv

```python
class Ball:
    def __init__(self, x, y, fart_x, fart_y):
        self.x = x
        self.y = y
        self.fart_x = fart_x
        self.fart_y = fart_y

    def flytt(self, bredde, hoyde):
        self.x += self.fart_x
        self.y += self.fart_y
        if self.x < 0 or self.x > bredde:       # traff veggen til venstre eller høyre
            self.fart_x = -self.fart_x
        if self.y < 0 or self.y > hoyde:
            self.fart_y = -self.fart_y

    def tegn(self, lerret):
        lerret.create_oval(self.x - 10, self.y - 10, self.x + 10, self.y + 10, fill='red')


baller = [Ball(50, 50, 3, 2), Ball(200, 100, -2, 4)]


def oppdater():
    lerret.delete('all')
    for ball in baller:
        ball.flytt(400, 300)
        ball.tegn(lerret)
    vindu.after(20, oppdater)
```

Hver ball husker sin egen posisjon og fart. Løkka i `oppdater` trenger ikke vite noe om ballene, bare at de kan `flytt` og `tegn`. Det er **abstraksjon**.

Får ballene og firkantene hver sin `tegn`, kan de ligge i samme liste. Det er **polymorfisme**, akkurat som `spis` for hund og fisk i kapittel 2.

**På eksamen:** H2025 oppgave 8 er plankton som faller og et bunndyr som vokser. Hvert plankton er et objekt med posisjon og fart.

### Oppgave

Lag 20 baller med tilfeldig posisjon og fart som spretter rundt i vinduet.

<details><summary>Løsning</summary>

```python
import random
import tkinter as tk

BREDDE = 400
HOYDE = 300


class Ball:
    def __init__(self, x, y, fart_x, fart_y):
        self.x = x
        self.y = y
        self.fart_x = fart_x
        self.fart_y = fart_y

    def flytt(self):
        self.x += self.fart_x
        self.y += self.fart_y
        if self.x < 10 or self.x > BREDDE - 10:
            self.fart_x = -self.fart_x
        if self.y < 10 or self.y > HOYDE - 10:
            self.fart_y = -self.fart_y

    def tegn(self, lerret):
        lerret.create_oval(self.x - 10, self.y - 10, self.x + 10, self.y + 10, fill='red')


vindu = tk.Tk()
lerret = tk.Canvas(vindu, width=BREDDE, height=HOYDE, bg='white')
lerret.pack()

baller = []
for i in range(20):
    x = random.randint(20, BREDDE - 20)
    y = random.randint(20, HOYDE - 20)
    baller.append(Ball(x, y, random.choice([-3, 3]), random.choice([-2, 2])))


def oppdater():
    lerret.delete('all')
    for ball in baller:
        ball.flytt()
        ball.tegn(lerret)
    vindu.after(20, oppdater)


oppdater()
vindu.mainloop()
```

Kanten sjekkes med radius 10, så ballen snur når kanten av ballen treffer veggen, ikke midten.

</details>

---

## 6. Simulering på rutenett

```python
class Celle:
    def __init__(self):
        self.levende = random.random() < 0.3      # 30 % sjanse for å starte levende

    def farge(self):
        if self.levende:
            return 'black'
        return 'white'


rutenett = []
for rad in range(RADER):
    rekke = []
    for kol in range(KOLONNER):
        rekke.append(Celle())
    rutenett.append(rekke)

celle = rutenett[rad][kol]                          # rad først, så kolonne
```

Et rutenett er en **liste med lister**. `rutenett[rad][kol]` er ett `Celle`-objekt.

`random.random() < 0.3` er sann i 30 % av tilfellene. Slik lager du sannsynlighet: et tre vokser med 0,3 % sjanse, lynet slår ned med 0,03 %.

**Oppdater alle cellene samlet.** Regn ut den nye tilstanden for alle cellene først, og endre dem etterpå. Endrer du én og én, påvirker de nye verdiene naboene i samme steg.

**Naboene** til `(rad, kol)` er de åtte rutene rundt. Sjekk at naboen er innenfor rutenettet før du bruker den.

**På eksamen:** V2024 oppgave 10 (Game of Life, «alle cellene skal oppdateres samlet») og V2025 oppgave 9 (skogbrann som sprer seg til nabotrærne).

### Oppgave

Skriv funksjonen `antall_naboer(rutenett, rad, kol)`, som teller hvor mange av de åtte naboene som er levende. Test den på et 3 × 3-rutenett der alle er levende. Midtcella skal ha 8, og et hjørne 3.

<details><summary>Løsning</summary>

```python
class Celle:
    def __init__(self, levende):
        self.levende = levende


def antall_naboer(rutenett, rad, kol):
    antall = 0
    for dr in [-1, 0, 1]:
        for dk in [-1, 0, 1]:
            if dr == 0 and dk == 0:
                continue                         # cella selv er ikke en nabo
            r = rad + dr
            k = kol + dk
            if 0 <= r < len(rutenett) and 0 <= k < len(rutenett[0]):
                if rutenett[r][k].levende:
                    antall += 1
    return antall


rutenett = []
for rad in range(3):
    rekke = []
    for kol in range(3):
        rekke.append(Celle(True))
    rutenett.append(rekke)

assert antall_naboer(rutenett, 1, 1) == 8
assert antall_naboer(rutenett, 0, 0) == 3
print('Testene består')
```

`dr` og `dk` går fra −1 til 1, så de to løkkene besøker de ni rutene rundt og med cella. `continue` hopper over cella selv.

</details>

---

## 7. Fellene som tar flest

| Felle | Hva som skjer |
|---|---|
| kode under `mainloop()` | kjører først når vinduet lukkes |
| glemt `pack()` | vinduet er tomt |
| x og y byttet om i rutenettet | rutenettet blir speilet eller havner utenfor |
| regner som om y øker oppover | figuren havner opp ned |
| `while True` eller `time.sleep` i stedet for `after` | vinduet henger og tegnes aldri |
| glemt `lerret.delete('all')` | figuren lager et spor |
| `after(20, oppdater())` med parentes | funksjonen kaller seg selv med en gang, og programmet krasjer med `RecursionError` |
| oppdaterer cellene én og én | de nye verdiene påvirker naboene i samme steg |
| nabo utenfor rutenettet | `IndexError`, eller `rutenett[-1]` som gir raden i den andre enden |

---

## Filene i kapittelet

Hver fil med tkinter åpner ett vindu per seksjon eller oppgave. Lukk vinduet, så kommer det neste.

| Mappe | Uke | Innhold |
|---|---|---|
| [`4A_tegning`](4A_tegning) | 49 | vindu, Canvas, figurer, koordinater, rutenett og kart fra en liste med lister |
| [`4B_animasjon_og_simulering`](4B_animasjon_og_simulering) | 49–50 | bevegelse med `after`, objekter som tegner seg selv, og Game of Life |

### 4A Tegning

| Fil | Hva det er |
|---|---|
| `4A_gjennomgang.py` | fra et tomt vindu til en tilfeldig skog, ett vindu per seksjon |
| `4A_oppgaver.py` | oppgavene. Oppgave 6 er starten på eksamen V2025 oppgave 9 |

### 4B Animasjon og simulering

| Fil | Hva det er |
|---|---|
| `4B_okt1_gjennomgang.py` | `after`, en ball som spretter, ballen som objekt, mange baller og polymorfisme |
| `4B_okt2_gjennomgang.py` | Game of Life fra eksamen V2024 oppgave 10, med testprogram og klikk |
| `4B_oppgaver.py` | oppgave 1–5 hører til økt 1, 6–9 til økt 2 |
