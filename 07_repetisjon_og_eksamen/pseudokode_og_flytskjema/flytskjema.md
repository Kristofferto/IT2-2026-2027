# Flytskjema

Et flytskjema er en algoritme tegnet som figurer og piler. På eksamen skal du lese et flytskjema, finne pseudokoden som passer, eller tegne et selv og levere det som PDF.

## Figurene

| Figur | Brukes til | Pseudokode |
|---|---|---|
| avrundet boks | start og stopp | |
| skjev boks (parallellogram) | inn- og utdata | `READ`, `DISPLAY` |
| rektangel | en handling | `SET`, `INCREMENT` |
| rombe | et valg med to utganger, ja og nei | `IF`, `WHILE` |
| pil | hva som skjer etterpå | |

En rombe med en pil som går **tilbake** oppover, er en løkke. En rombe der begge pilene går **videre** nedover, er en `IF`.

## Eksamen V2023, oppgave 4

Hvilken pseudokode passer til flytskjemaet?

```mermaid
flowchart TD
    A([START]) --> B[n = 0]
    B --> C{n > 9?}
    C -- ja --> S([STOPP])
    C -- nei --> D[n = n + 1]
    D --> E[/DISPLAY n/]
    E --> C
```

Det er oppgave 2 i `pseudokode_oppgaver.py`. Lag en sporingstabell for hver av de fire sekvensene, og se hvilken som viser det samme som skjemaet.

## Eksamen H2023, oppgave 5

Billettpris: til og med 15 år 30 kr, fra 67 år 35 kr, ellers 50 kr.

```mermaid
flowchart TD
    A([START]) --> B[/READ alder/]
    B --> C{alder <= 15?}
    C -- ja --> D[pris = 30]
    C -- nei --> E{alder >= 67?}
    E -- ja --> F[pris = 35]
    E -- nei --> G[pris = 50]
    D --> H[/DISPLAY pris/]
    F --> H
    G --> H
    H --> S([STOPP])
```

Her går alle pilene videre nedover. Det er to `IF`-er inni hverandre, ikke en løkke.

## Slik tegner du på eksamen

Eksamen sier «lag flytdiagrammet i et egnet program, og lever det som PDF».

1. Åpne [app.diagrams.net](https://app.diagrams.net). Det er gratis og trenger ingen konto.
2. Velg **Create New Diagram** og **Blank Diagram**.
3. Under **Flowchart** til venstre ligger figurene. Dra dem inn, og dra piler fra kanten av én figur til neste.
4. Dobbeltklikk på en pil for å skrive **ja** eller **nei** på den.
5. **File → Export as → PDF**, og legg PDF-en i mappa du leverer.

Har du dårlig tid, kan du tegne på papir og ta bilde, men sjekk først at det er lov på den prøven.
