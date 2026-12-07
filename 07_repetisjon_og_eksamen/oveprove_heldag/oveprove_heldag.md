---
title: Øveprøve til heldagsprøven i IT2
---


Navn: ______________________________________

## Slik bruker du øveprøven

Øveprøven er bygd akkurat som heldagsprøven fredag 11.12: samme oppbygning, samme anbefalte tider og samme slags oppgaver. Oppgavene og datasettet er andre enn på prøven.

Du jobber alene med øveprøven i timen onsdag 09.12, som på prøven.

- **Del 1** (oppgave 1–5) gjør du på papir, uten PC, på 25 minutter.
- **Del 2** (oppgave 6–9) gjør du på PC resten av timen. Start med oppgave 8 og så 9. Oppgave 6 og 7, og det du ikke rekker, gjør du hjemme. Skriv i `oppgave6.py` til `oppgave9.py` i mappa `oveprove_heldag`, eller kopier mappa til din egen mappe først. Datafila ligger i `data/`. Bruk den anbefalte tida, så ser du hvor langt du rekker.
- Løsningsforslaget kommer torsdag 10.12, så du kan sjekke deg selv før fredag.

**Står du fast på en deloppgave, gå videre.** Det gjelder på prøven også.

<!-- sideskift -->

# Del 1 – Forståelse og pseudokode på papir

Anbefalt tid for hele del 1: 25 minutter. Les koden og tenk deg fram. Du skal ikke kjøre den.

**Oppgave 1** Hvilket av ordene **arv**, **polymorfisme**, **innkapsling** og **abstraksjon** passer best til hver situasjon? Bruk hvert ord én gang.

a) `class Varmepumpe(Apparat):` legger bare til `cop`. Resten kommer fra `Apparat`.

____________________________________________________________

b) Effekten heter `_effekt`, og den kan bare endres gjennom `sett_effekt()`, som avviser negative tall.

____________________________________________________________

c) Løkka `for a in apparater: total += a.forbruk(timer)` gir riktig svar både for ovnen og for kjøleskapet, som regner forbruket på hver sin måte.

____________________________________________________________

d) Strømappen viser «Du har brukt 12 kWh i dag», uten at du ser hvordan målerdataene hentes og regnes ut.

____________________________________________________________

<!-- sideskift -->

**Oppgave 2** Hvilket forhold er det mellom klassene? Velg mellom **assosiasjon**, **aggregering**, **komposisjon**, **generalisering** og **avhengighet**.

```python
class Hus:
    def __init__(self, adresse):
        self.adresse = adresse
        self.maler = Strommaler()


class Stromleverandor:
    def __init__(self):
        self.kunder = []

    def ny_kunde(self, hus):
        self.kunder.append(hus)


class Faktura:
    def lag(self, maler, pris):
        return maler.forbruk() * pris
```

a) `Hus` og `Strommaler`:

____________________________________________________________

b) `Stromleverandor` og `Hus`:

____________________________________________________________

c) `Faktura` og `Strommaler`:

____________________________________________________________

d) Tegn forholdet mellom `Stromleverandor` og `Hus` i et klassediagram, med riktig symbol og antall i hver ende. Du trenger bare navnet i boksene.

```






```

<!-- sideskift -->

**Oppgave 3** Les pseudokoden. Lista viser strømforbruket i kWh time for time.

```
SET forbruk TO [2, 5, 9, 4, 7, 1]
SET hoyest TO 0
SET time TO 0
FOR i fra og med 0 til og med 5
    IF forbruk[i] > hoyest
        SET hoyest TO forbruk[i]
        SET time TO i
    ENDIF
ENDFOR
DISPLAY time
DISPLAY hoyest
```

a) Hva vises? Lag gjerne en sporingstabell.

____________________________________________________________

____________________________________________________________

b) Forklar med én setning hva algoritmen finner.

____________________________________________________________

____________________________________________________________

**Oppgave 4** En strømavtale koster 1 kr per kWh for de første 100 kWh, og 2 kr per kWh for resten.

a) Fyll inn det som mangler, så funksjonen returnerer prisen i kroner.

```
FUNCTION pris(kwh)
    IF kwh <= ________
        RETURN ________
    ELSE
        RETURN 100 + (kwh - ________) * ________
    ENDIF
ENDFUNCTION
```

b) Hva returnerer `pris(150)`?

____________________________________________________________

<!-- sideskift -->

**Oppgave 5** Hva skriver programmet ut? Skriv begge linjene.

```python
class Apparat:
    def __init__(self, navn, watt):
        self.navn = navn
        self.watt = watt

    def kwh(self, timer):
        return self.watt * timer / 1000

    def __str__(self):
        return f'{self.navn}: {self.watt} W'


class Varmepumpe(Apparat):
    def __init__(self, navn, watt, cop):
        super().__init__(navn, watt)
        self.cop = cop

    def kwh(self, timer):
        return super().kwh(timer) / self.cop


ting = [Apparat('Ovn', 1000), Varmepumpe('VP', 1200, 3)]
for t in ting:
    print(t, t.kwh(5))
```

Utskrift:

____________________________________________________________

____________________________________________________________

<!-- sideskift -->

# Del 2 – Programmering

Datafila `data/strompris.csv` er fra SSB, tabell 09387 i Statistikkbanken: kraftpris, nettleie og støtte for husholdninger per kvartal, fra 2012 til 3. kvartal 2026, i øre per kWh. Åpne den i VS Code og se på den før du leser den inn.

## Oppgave 6 – Drøfting (anbefalt tid 20 minutter)

Skriv svaret i `oppgave6.py`, mellom de tre anførselstegnene.

Alle hjem har en smart strømmåler som registrerer forbruket hver time. Familien til Sara på 17 år får tilbud om en gratis app fra et selskap som ikke er nettselskapet. Gir familien appen tilgang til målerdataene, kan den lade elbilen og varme opp vannet når strømmen er billigst, og familien sparer penger. Appen ser da strømforbruket time for time, og selskapet lagrer dataene.

Drøft om familien bør gi appen tilgang. Gi teksten en tittel. Formuler dilemmaet, få fram argumenter for og mot, bruk fagbegreper, og avslutt med en egen vurdering. Skriv mellom 250 og 400 ord.

## Oppgave 7 – Klasse (anbefalt tid 30 minutter)

Skriv svaret i `oppgave7.py`. Klassediagrammet viser to klasser. En strømmåler har målingene for ett døgn, én for hver time.

```
+---------------------------+          +-------------------------------------+
|          Maling           |          |             Strommaler              |
+---------------------------+   0..*   +-------------------------------------+
| - time: int               |----------| - malepunkt: str                    |
| - kwh: float              |          | - malinger: list                    |
+---------------------------+          +-------------------------------------+
| + __str__(): str          |          | + registrer(maling: Maling)         |
+---------------------------+          | + totalt(): float                   |
                                       | + topptime(): Maling                |
                                       | + kostnad(priser: list): float      |
                                       +-------------------------------------+
```

**a)** Lag klassen `Maling`. Konstruktøren skal kaste `ValueError` hvis `time` ikke er fra 0 til 23, eller hvis `kwh` er negativt. `__str__` skal gi for eksempel `Kl. 07: 4.0 kWh`.

**b)** Lag klassen `Strommaler`. `malinger` starter som en tom liste.

**c)** `registrer(maling)` legger målingen til i lista. Finnes det allerede en måling for samme time, skal metoden kaste `ValueError` i stedet.

**d)** `totalt()` returnerer summen av alle målingene, og `topptime()` returnerer målingen med høyest forbruk, eller `None` hvis det ikke er noen målinger. Bruk løkker, ikke `sum()` eller `max()`.

**e)** `kostnad(priser)` får en liste med 24 priser i kr per kWh, én for hver time, og returnerer hva døgnet kostet.

**f)** Skriv et testprogram med `assert` og `try`/`except` som viser at klassene virker, også at unntakene kastes.

<!-- sideskift -->

## Oppgave 8 – Dataanalyse (anbefalt tid 40 minutter)

Skriv svaret i `oppgave8.py`. Bruk `data/strompris.csv`. Her er ferdige funksjoner i pandas lov.

Får du ikke til a), finner du reservedata i `oppgave8.py`. Da kan du gjøre b) til f) likevel. Slik er det på prøven også.

**a)** Les fila med `pd.read_csv`, slik at prisene blir tall. Skriv en kommentar til hver innstilling du bruker, som sier hvorfor den trengs.

**b)** Gi kolonnene de korte navnene `kvartal`, `kraftpris`, `nettleie`, `i_alt`, `etter_stotte` og `stotte`.

**c)** Skriv ut en tabell med de fem kvartalene da prisen i alt var høyest, med kraftpris, nettleie og pris i alt, sortert fra dyrest.

**d)** La brukeren velge et år fra en nummerert meny. Programmet skal ikke krasje hvis brukeren skriver noe som ikke er et tall, eller et tall utenfor menyen.

**e)** Tegn et søylediagram over prisen i alt og prisen etter støtte for kvartalene i året brukeren valgte. Tittelen skal si hvilket år figuren viser.

**f)** Regn ut gjennomsnittet av prisen i alt for hvert år. Skriv i en kommentar hvilket år som var dyrest og billigst, fra hvilket kvartal myndighetene ga strømstøtte, og hvorfor snittet for 2026 ikke kan sammenlignes rett med de andre årene.

<!-- sideskift -->

## Oppgave 9 – Simulering (anbefalt tid 40 minutter)

Skriv svaret i `oppgave9.py`. Vinduet og en tom `oppdater` med `after` står ferdig nederst i fila.

En robotstøvsuger går rundt i et rom på 12 × 12 ruter. Hver rute har støv fra 0 til 3.

- I hvert steg får hver rute ett nivå mer støv med sannsynligheten `p`, men aldri mer enn 3.
- Så flytter roboten seg til den naboruta over, under, til venstre eller til høyre som har mest støv, og gjør den ren. Har ingen av naboene støv, går den til en tilfeldig nabo.
- Hvert flytt bruker én enhet batteri. Er batteriet tomt, står roboten stille.
- Roboten starter oppe til venstre.

```
+----------------------+        +-----------------------------------------+
|         Rute         |        |               Simulering                |
+----------------------+  0..*  +-----------------------------------------+
| - stov: int          |--------| - rader: int                            |
+----------------------+        | - kolonner: int                         |
| + legg_til_stov()    |        | - p: float                              |
| + rengjor()          |        | - rom: list                             |
+----------------------+        | - robot: Robot                          |
                                +-----------------------------------------+
+----------------------+   1    | + naboer(rad: int, kol: int): list      |
|        Robot         |--------| + steg()                                |
+----------------------+        | + totalt_stov(): int                    |
| - rad: int           |        +-----------------------------------------+
| - kol: int           |
| - batteri: int       |
+----------------------+
| + flytt_til(rad, kol)|
+----------------------+
```

**a)** Lag klassene `Rute` og `Robot`. `legg_til_stov()` øker støvet med 1, men aldri over 3. `flytt_til(rad, kol)` flytter roboten og trekker én fra batteriet.

**b)** Lag klassen `Simulering` med et rutenett av `Rute`-objekter og en robot. `naboer(rad, kol)` returnerer posisjonene over, under, til venstre og til høyre, uten å gå utenfor rommet.

**c)** `steg()` gjennomfører ett steg, og `totalt_stov()` summerer støvet i hele rommet.

**d)** Skriv et testprogram med `assert` for logikken, uten grafikk. Bruk et rom på 3 × 3 og `p = 0`, og legg støv i et par ruter selv.

**e)** Tegn rommet med én farge per støvnivå og roboten som en sirkel, og vis batteriet og det totale støvet øverst. Simuleringen skal stoppe og vise «Ferdig» når batteriet er tomt.

**f)** Et hakk over: et klikk på en rute søler masse støv der. Er batteriet tomt, får roboten litt mer batteri og starter igjen.
