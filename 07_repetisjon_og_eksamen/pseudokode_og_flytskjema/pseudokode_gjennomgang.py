# IT2 - pseudokode og flytskjema, mandag uke 47
# Pseudokoden står i kommentarer. Python-koden under gjør det samme.
# Flytskjemaene er tegnet i flytskjema.md, som GitHub viser som figurer.


# 1. Problemet pseudokode løser

# På eksamen står algoritmer ofte uten Python. Grunnen er at ikke alle
# som tar eksamen, har lært det samme programmeringsspråket.
# Pseudokode er en algoritme skrevet med ord og faste nøkkelord.
# Den kan ikke kjøres, men alle som kan programmere, kan lese den.
#
# Eksamen H2023, oppgave 1: hva er IKKE et kjennetegn på pseudokode?
#   Den har uformell syntaks.
#   Den ligner på vanlig menneskespråk.
#   Den kan kjøres direkte på en datamaskin.     <- riktig svar
#   Den brukes ofte i planleggingsfasen av programmering.


# 2. Ordene

#   SET x TO 5                  x = 5
#   READ alder                  alder = int(input())
#   DISPLAY x                   print(x)
#   IF ... ELSE IF ... ELSE     if ... elif ... else
#   ENDIF                       slutten på if-blokka
#   FOR hvert tall i liste      for tall in liste:
#   WHILE x LESSER THAN 10      while x < 10:
#   FUNCTION navn(a) ...        def navn(a):
#   RETURN x                    return x
#   CALL bytt()                 bytt()
#   EQUAL TO, NOT EQUAL TO      ==, !=
#   GREATER THAN, LESSER THAN   >, <
#   INCREMENT i, DECREMENT i    i += 1, i -= 1
#   a[i]                        a[i], element nummer i i lista a
#
# Eksamen sier selv at du kan bruke din egen standard,
# bare den er tydelig. Hold deg til samme ord hele veien.

#   READ alder
#   IF alder GREATER THAN OR EQUAL TO 18
#       DISPLAY "Voksen"
#   ELSE
#       DISPLAY "Ung"
#   ENDIF

alder = 17
if alder >= 18:
    print('Voksen')
else:
    print('Ung')

# READ blir input() i et program. Her står alderen fast,
# så fila kan kjøres uten å skrive noe.


# 3. Les pseudokode med en sporingstabell

#   SET n TO 1
#   SET sum TO 0
#   WHILE n LESSER THAN OR EQUAL TO 4
#       SET sum TO sum + n * n
#       INCREMENT n
#   ENDWHILE
#   DISPLAY sum
#
# Hva vises? Ikke gjett. Lag en tabell med én kolonne per variabel,
# og skriv en ny linje hver gang en verdi endrer seg:
#
#   n    sum
#   1    0
#   1    1      0 + 1 * 1
#   2    1
#   2    5      1 + 2 * 2
#   3    5
#   3    14     5 + 3 * 3
#   4    14
#   4    30     14 + 4 * 4
#   5    30     5 er ikke <= 4, løkka stopper
#
# Svaret er 30.

n = 1
summen = 0
while n <= 4:
    summen += n * n
    n += 1
print(summen)

# Tabellen er hele strategien. Den tar to minutter, og den slår å gjette.
# Variabelen heter summen i Python, fordi sum er en innebygd funksjon.


# 4. «Fra og med» og «til og med»

#   FOR hvert tall i fra og med 1 til og med n

for i in range(1, 5 + 1):
    print(i, end=' ')
print()

# range stopper FØR sluttverdien. «Til og med n» blir derfor range(1, n + 1).
# Det er den vanligste feilen når pseudokode skal bli Python.

#   SET a[0] TO 0
#   SET a[1] TO 1
#   FOR hvert heltall i fra og med 2 til n
#       SET a[i] TO a[i-1] + a[i-2]
#   ENDFOR

a = [0, 1]
for i in range(2, 10 + 1):
    a.append(a[i - 1] + a[i - 2])
print(a)

# Eksamen V2024, oppgave 5. a[i] er element nummer i i lista.
# I Python må lista vokse med append, fordi a[2] ikke finnes før vi lager det.
# Hvert tall er summen av de to før. Det er Fibonacci-tallene.


# 5. Sorter linjene

# Eksamen gir deg linjene i feil rekkefølge, uten innrykk.
# Eksamen V2023, oppgave 5: finn det største av tre tall.
#
#   DISPLAY tall1 + " er størst"
#   ELSE IF tall2 GREATER THAN tall3
#   DISPLAY tall2 + " er størst"
#   ENDIF
#   DISPLAY tall3 + " er størst"
#   READ tall1, tall2, tall3
#   ELSE
#   IF tall1 GREATER THAN tall2 AND tall1 GREATER THAN tall3
#
# Slik går du fram:
#   1. Hva må skje først? READ, eller SET.
#   2. Hva må stå til slutt? ENDIF, ENDFOR, eller DISPLAY av svaret.
#   3. Hver IF har én ENDIF. ELSE IF og ELSE står mellom dem.
#   4. Under hver IF og ELSE står det som skal skje. Det får innrykk.
#   5. Les det ferdige resultatet med tre tall du velger selv.
#
#   READ tall1, tall2, tall3
#   IF tall1 GREATER THAN tall2 AND tall1 GREATER THAN tall3
#       DISPLAY tall1 + " er størst"
#   ELSE IF tall2 GREATER THAN tall3
#       DISPLAY tall2 + " er størst"
#   ELSE
#       DISPLAY tall3 + " er størst"
#   ENDIF

tall1, tall2, tall3 = 4, 9, 2
if tall1 > tall2 and tall1 > tall3:
    print(f'{tall1} er størst')
elif tall2 > tall3:
    print(f'{tall2} er størst')
else:
    print(f'{tall3} er størst')

# Test med tre rekkefølger: størst først, i midten og sist.
# Én test er ikke nok til å vite at rekkefølgen er riktig.


# 6. Fra Python til pseudokode


def antall_over(grense, tall):
    """Returnerer hvor mange av tallene som er større enn grensen."""
    antall = 0
    for t in tall:
        if t > grense:
            antall += 1
    return antall


print(antall_over(10, [4, 12, 15, 9, 30]))

#   FUNCTION antallOver(grense, tall)
#       SET antall TO 0
#       FOR hvert t i tall
#           IF t GREATER THAN grense
#               INCREMENT antall
#           ENDIF
#       ENDFOR
#       RETURN antall
#   ENDFUNCTION
#
#   DISPLAY antallOver(10, [4, 12, 15, 9, 30])
#
# Ingen kolon, ingen range, ingen append. Alle blokker får END.
# Pseudokoden beskriver hva som skjer, ikke hvordan Python skriver det.


# 7. Flytskjema

# Et flytskjema er en algoritme tegnet som figurer og piler.
# Se figurene i flytskjema.md.
#
#   (  START  )      avrundet: start og stopp
#   /  READ x /      skjev: inn- og utdata, READ og DISPLAY
#   [ SET x  ]       rektangel: en handling
#   < x > 9? >       rombe: et valg med to utganger, ja og nei
#   ---->            pil: hva som skjer etterpå
#
# Eksamen V2023, oppgave 4:
#
#            ( START )
#                |
#            [ n = 0 ]
#                |
#    +----> < n > 9? > --ja--> ( STOPP )
#    |           | nei
#    |       [ n = n + 1 ]
#    |           |
#    |       / DISPLAY n /
#    |           |
#    +-----------+
#
# Pilen som går tilbake opp til romben, er en løkke.
# En rombe med en pil tilbake betyr WHILE.

n = 0
while not n > 9:
    n += 1
    print(n, end=' ')
print()

# Skjemaet viser 1 til 10. Romben spør «n > 9?», og løkka går
# så lenge svaret er nei. Derfor not n > 9, som er det samme som n <= 9.


# 8. Planlegg før du koder

# Pseudokode og flytskjema brukes i planleggingen, før koden skrives.
# Det er det samme som klassediagrammet i uke 46: en tegning av
# programmet som andre kan lese og rette før det finnes kode.
#
# Eksamen H2023, oppgave 5, ber om et flytskjema for billettpriser:
# barn til og med 15 år 30 kr, voksen 50 kr, fra 67 år 35 kr.
# Tegn det først. Se så hvor lett koden blir.


def billettpris(alder):
    """Returnerer billettprisen for en kjøper med denne alderen."""
    if alder <= 15:
        return 30
    elif alder >= 67:
        return 35
    else:
        return 50


for alder in [15, 16, 66, 67]:
    print(f'{alder} år: {billettpris(alder)} kr')

# Grenseverdiene 15, 16, 66 og 67 er testene som avslører feil.
# Det ser vi mer på i systemutvikling i uke 48: en testplan.
