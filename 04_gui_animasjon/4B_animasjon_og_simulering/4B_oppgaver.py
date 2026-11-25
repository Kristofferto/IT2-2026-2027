"""
IT2 4B - BEVEGELSE OG SIMULERING PÅ RUTENETT
Oppgave 1-5 hører til økt 1 (bevegelse), 6-9 til økt 2 (simulering).

Rekker du ikke alt: oppgave 2, 4, 6 og 7 er de viktigste.
Oppgave 9 ligger et hakk over eksamen.
"""

"""
1. FIRKANT SOM KJØRER

  a) En firkant på 40 × 40 kjører fra venstre mot høyre med after.
  b) Når den er helt ute til høyre, starter den på nytt fra venstre.
  c) Firkanten skal også flytte seg litt nedover hver gang den starter på nytt.
"""

"""
2. SPRETTBALL

  a) En ball spretter mellom alle fire veggene.
  b) Ballen bytter farge hver gang den treffer en vegg.
  c) Tell hvor mange ganger den har truffet en vegg, og vis tallet øverst.
"""

"""
3. BALLEN SOM KLASSE

  a) Lag klassen Ball med x, y, fart_x, fart_y og farge, og metodene
     flytt() og tegn(lerret).
  b) Lag ti baller med tilfeldig posisjon, fart og farge i en liste.
  c) Lag en subklasse Gummiball som blir litt saktere hver gang den
     treffer gulvet. Hint: gang farten med 0.9.
"""

"""
4. SNØ SOM FALLER

Forberedelse til eksamen H2025, oppgave 8, der plankton faller mot bunnen.

  a) Lag klassen Snofnugg med x, y og fart. flytt() lar det falle rett ned,
     og tegn(lerret) tegner en liten hvit sirkel.
  b) Lag 60 snøfnugg på tilfeldige steder med tilfeldig fart, på mørk bakgrunn.
  c) Når et snøfnugg er ute nederst, starter det på nytt øverst på en
     tilfeldig x.
  d) La metoden er_nede(hoyde) returnere True når fnugget har nådd bunnen.
     Bruk den i c).
"""

"""
5. HVA SKJER, OG HVORFOR?

Svar i kommentarer før du prøver.

  a) Hva skjer hvis du bruker while True og time.sleep(0.02) i stedet for after?
  b) Hva skjer med vindu.after(20, oppdater()) med parentes?
  c) Hva skjer hvis du glemmer lerret.delete('all') i oppdater?
  d) Hvorfor snur ballen med fart_x = -fart_x, og ikke med fart_x = 0?
"""

"""
6. GAME OF LIFE: TELL OG STOPP

Bruk Celle og Brett fra gjennomgangen.

  a) Stopp simuleringen når ingen celler lever, og skriv «Alle er døde».
  b) Stopp også hvis to generasjoner etter hverandre er helt like.
     Hint: lag en liste med True og False for hele brettet, og sammenlign.
  c) Mellomrom setter simuleringen på pause. Hint: vindu.bind('<space>', pause).
"""

"""
7. EN SKOG SOM VOKSER

Forberedelse til eksamen V2025, oppgave 9, som vi tar i uke 51.

  a) Lag klassen Rute med tilstanden 'tom' eller 'tre', og metoden farge().
  b) Lag klassen Skog med et rutenett av Rute-objekter, som alle starter tomme.
  c) Metoden vokse(sannsynlighet): hver tom rute blir et tre med den
     sannsynligheten. Bruk 0.003.
  d) Tegn skogen med after, og vis antall trær under rutenettet.
  e) Skriv et testprogram: med sannsynlighet 1 skal alle rutene bli trær
     etter ett steg, og med sannsynlighet 0 ingen.
"""

"""
8. PSEUDOKODE

  a) Skriv metoden antall_naboer fra gjennomgangen som pseudokode.
  b) En elev har skrevet neste_generasjon slik:

        for rad in range(self.rader):
            for kol in range(self.kolonner):
                naboer = self.antall_naboer(rad, kol)
                celle = self.celler[rad][kol]
                if celle.levende:
                    celle.levende = naboer == 2 or naboer == 3
                else:
                    celle.levende = naboer == 3

     Koden kjører uten feil, men blinkeren virker ikke. Hvorfor?
"""

"""
9. ET HAKK OVER: GLIDEREN

En glider er fem levende celler som flytter seg ett steg på skrå hver fjerde
generasjon:

    . X .
    . . X
    X X X

  a) Sett en glider øverst til venstre på et tomt brett på 10 × 10.
  b) Skriv et testprogram: etter fire generasjoner skal de levende cellene
     være de samme, bare flyttet én rad ned og én kolonne til høyre.
  c) La brettet henge sammen i kantene, slik at en celle i høyre kant har
     naboer i venstre kant. Hint: (kol + dk) % kolonner.
  d) Hva skjer med glideren når den kommer til kanten, med og uten c)?
"""
