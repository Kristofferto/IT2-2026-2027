"""
IT2 - PSEUDOKODE OG FLYTSKJEMA
Mandag uke 47. Alle oppgavene hører til denne økta.

Pseudokode står på alle eksamenene fra V2023 til H2025, og de fleste
oppgavene her er hentet derfra. Svar på papir eller i kommentarer først,
og skriv Python etterpå for å sjekke deg selv.

Flytskjemaene tegner du i app.diagrams.net. Se flytskjema.md.

Rekker du ikke alt: oppgave 1, 2, 3 og 5 er de viktigste.
Oppgave 9 ligger et hakk over eksamen.
"""

"""
1. SPORINGSTABELL

Lag en sporingstabell for hver av dem, og finn hva som vises.
Ikke kjør koden før du har svart.

  a)  SET x TO 2
      SET y TO 10
      WHILE x LESSER THAN y
          SET x TO x * 2
          DECREMENT y
      ENDWHILE
      DISPLAY x, y

  b)  FOR hvert tall i fra og med 1 til og med 6
          IF tall % 3 EQUAL TO 0
              DISPLAY "fizz"
          ELSE
              DISPLAY tall
          ENDIF
      ENDFOR

  c)  FUNCTION f(liste)
          SET svar TO liste[0]
          FOR hvert t i liste
              IF t LESSER THAN svar
                  SET svar TO t
              ENDIF
          ENDFOR
          RETURN svar
      ENDFUNCTION

      DISPLAY f([7, 3, 9, 1, 4])

  d) Hva gjør funksjonen i c)? Gi den et bedre navn.
  e) Skriv a), b) og c) i Python, og sjekk svarene dine.
"""


"""
2. FRA FLYTSKJEMA TIL PSEUDOKODE
Eksamen V2023, oppgave 4

Flytskjemaet står i flytskjema.md. Slik ser det ut med tekst:

  START -> n = 0 -> n > 9?  ja: STOPP
                            nei: n = n + 1 -> DISPLAY n -> tilbake til n > 9?

Hvilken av sekvensene gjør det samme som flytskjemaet?

  1:  SET n TO 1
      WHILE n LESSER THAN OR EQUAL TO 10
          INCREMENT n
          DISPLAY n
      ENDWHILE

  2:  SET n TO 0
      FOR hver n LESSER THAN OR EQUAL TO 10
          DISPLAY n
      ENDFOR

  3:  SET n TO 1
      WHILE n LESSER THAN 10
          DISPLAY n
          INCREMENT n
      ENDWHILE

  4:  SET n TO 1
      FOR hver n LESSER THAN OR EQUAL TO 10
          DISPLAY n
      ENDFOR

  a) Hvilke tall viser flytskjemaet?
  b) Hvilke tall viser hver av de fire sekvensene?
  c) Hvilken sekvens passer?
  d) Skriv flytskjemaet som Python med en while-løkke.
"""


"""
3. SORTER LINJENE
Eksamen H2024, oppgave 4

Programmet skal vise en melding ut fra temperaturen:

  Over 25 grader:           "Det er varmt."
  Mellom 10 og 25 grader:   "Det er mildt."
  Mellom 0 og 10 grader:    "Det er kjølig."
  Under 0 grader:           "Det er kaldt."

Linjene i uordnet rekkefølge:

  DISPLAY "Det er varmt."
  DISPLAY "Det er mildt."
  DISPLAY "Det er kjølig."
  DISPLAY "Det er kaldt."
  ELSE IF temperatur GREATER THAN OR EQUAL TO 0
  ELSE
  ELSE IF temperatur GREATER THAN OR EQUAL TO 10
  ENDIF
  IF temperatur GREATER THAN 25

  a) Sorter linjene, og gi dem innrykk.
  b) Skriv programmet i Python som en funksjon melding(temperatur)
     som returnerer teksten.
  c) Test funksjonen med 30, 25, 10, 9.5, 0 og -3.
     Hvilke av disse er grenseverdier, og hvorfor er det de som er viktigst å teste?
"""


"""
4. FULLFØR PSEUDOKODEN
Eksamen H2025, oppgave 3

FUNCTION beskrivDyr(n)
    SET resultat TO " "
    FOR hvert tall i fra 1 til n
        IF i % 2 EQUAL TO 0
            SET resultat TO resultat + "Blå "
        ELSE
            SET resultat TO resultat + "Rød "
        ENDIF
        // mangler pseudokode her for å legge til dyrenavn
    ENDFOR
    RETURN resultat
ENDFUNCTION

DISPLAY beskrivDyr(5)

Forventet resultat: Rød Mus Blå Mus Rød Katt Blå Mus Rød Hund

  a) Hvilken regel bestemmer dyret? Se på nummeret til hvert dyr.
  b) Skriv den manglende pseudokoden.
  c) Skriv funksjonen i Python, og sjekk at beskriv_dyr(5) gir det som står over.
  d) Hva blir dyr nummer 15? Spiller det noen rolle hvilken IF du skriver først?
"""


"""
5. FIBONACCI
Eksamen V2024, oppgave 5

SET n TO 10
SET a[0] TO 0
SET a[1] TO 1
FOR hvert heltall i fra og med 2 til n
    SET a[i] TO a[i-1] + a[i-2]
ENDFOR
DISPLAY a[n]

  a) Hva blir resultatet? Bruk en sporingstabell med i og a[i].
  b) Forklar algoritmen med egne ord.
  c) Endre algoritmen slik at den viser de ti første tallene som lages
     på denne måten og som er partall. Skriv pseudokoden.
  d) Tegn et flytskjema for algoritmen i c), og lagre det som PDF.
  e) Skriv c) i Python.
"""


"""
6. SKRIV PSEUDOKODE
Eksamen V2023, oppgave 3

Tallene 1, 3, 6, 10, 15, 21 og så videre kalles trekanttall.
Denne funksjonen regner ut trekanttall nummer n:

FUNCTION trekanttall(n)
    SET tn TO n * (n + 1) / 2
    RETURN tn
ENDFUNCTION

  a) Bruk funksjonen, og skriv pseudokoden til et program som regner
     ut og viser summen av de ti første trekanttallene.
  b) Skriv programmet i Python. Svaret skal bli 220.
"""


"""
7. FRA PYTHON TIL PSEUDOKODE

Denne funksjonen finner den lengste turen i en liste med Fjelltur-objekter,
slik som på prøven i uke 44.

    def lengste_tur(turer):
        lengst = turer[0]
        for tur in turer:
            if tur.distanse > lengst.distanse:
                lengst = tur
        return lengst

  a) Skriv funksjonen som pseudokode.
  b) Tegn den som et flytskjema.
  c) Hvorfor returnerer funksjonen hele objektet, og ikke bare distansen?
"""


"""
8. GJETT TALLET

Programmet har et hemmelig tall fra 1 til 100. Brukeren gjetter til hen
treffer, og får hver gang vite om gjetningen var for høy eller for lav.
Til slutt viser programmet hvor mange forsøk det tok.

  a) Skriv pseudokoden. Bruk READ for det brukeren skriver.
  b) Tegn flytskjemaet. Hvor går pilen tilbake?
  c) Skriv programmet i Python med input().
  d) Hva skjer hvis brukeren skriver «ti»? Legg inn try/except ValueError
     så programmet spør på nytt i stedet for å stoppe.
"""


"""
9. ET HAKK OVER: BOBLESORTERING
Eksamen H2023, oppgave 7

Lista a skal sorteres stigende. Man sammenligner hvert element med det neste,
og hvis elementet er størst, bytter de plass. Slik går man gjennom hele lista.
Dette gjentas til man kommer gjennom lista uten å bytte noe.

Her er a en liste med n elementer:

SET i TO 0
FOR hver i LESSER THAN n - 1
    IF a[i] GREATER THAN a[i+1]
        CALL byttPlass()
    ENDIF
ENDFOR

  a) Hva er lista etter at pseudokoden har kjørt én gang for a = [8, 5, 2, 6, 12]?
       [5, 8, 2, 6, 12]    [5, 2, 8, 6, 12]    [5, 2, 6, 8, 12]    [2, 5, 6, 8, 12]
  b) Utvid pseudokoden så den sorterer ferdig. Skriv også pseudokode for
     byttPlass. Forklar endringene.
  c) Skriv algoritmen i Python uten å bruke sort() eller sorted().
  d) Hvor mange ganger går løkka gjennom lista for [8, 5, 2, 6, 12]?
     Og for en liste som allerede er sortert?
"""
