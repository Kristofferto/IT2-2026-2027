"""
IT2 - REPETISJONSOPPGAVER, KAPITTEL 2
Onsdag uke 48. Heldagsprøven er fredag 11.12, på fagdagen.

Bolk A og B er som del 1 av heldagsprøven, uten PC.
C, D og E er programmering, som del 2. Ordlista i kapittel 2 er lov å bruke på prøven.

Rekker du ikke alt: gjør A, C og D først.
Bolk E ligger et hakk over prøven.
"""

"""
BOLK A - FORSTÅELSE UTEN PC

Svar i kommentarer.

  a) Eksamen V2024, oppgave 1. Hva beskriver best en klasse?
       En klasse er en instans av et objekt.
       En klasse er en funksjon som utfører en spesifikk oppgave.
       En klasse er en mal eller en prototype for objekter.
       En klasse er en metode for å lagre data.

  b) Eksamen H2023, oppgave 3. Hva er hovedprinsippet bak objektorientert
     programmering?
       å lage lineære og sekvensielle programkoder
       å bryte ned et problem i et sett med funksjoner
       å representere data og funksjoner som objekter
       å minimere bruken av variabler

  c) Hvilket av de fire ordene arv, polymorfisme, innkapsling og abstraksjon
     passer best?
       1. Saldoen kan bare endres gjennom sett_inn og ta_ut.
       2. Hund og Katt får navn og alder fra Dyr.
       3. Du kaller bil.start() uten å vite hvordan motoren virker.
       4. d.lag_lyd() gir «Voff» for en hund og «Mjau» for en katt.

  d) Eksamen H2024, oppgave 2. En egenskap (et felt) i objekter av en klasse
     inneholder objekter av en annen klasse. Hva er riktig type relasjon?
     Assosiasjon, generalisering, komposisjon eller aggregering?
     Hva måtte du visst for å være helt sikker?

  e) Hvilket forhold er det, og hvor står diamanten?
       1. Et Hus og Rom-ene som lages i konstruktøren til Hus
       2. Et Lag og Spiller-ne, som kan bytte lag
       3. Bil og Elbil
       4. En metode skriv_ut(printer) i klassen Dokument

  f) Hva skrives ut?

        class Instrument:
            def __init__(self, navn):
                self.navn = navn

            def spill(self):
                return '...'

            def __str__(self):
                return f'{self.navn} sier {self.spill()}'


        class Tromme(Instrument):
            def spill(self):
                return 'bom'


        class Gitar(Instrument):
            def __init__(self, navn, strenger):
                super().__init__(navn)
                self.strenger = strenger

            def spill(self):
                return 'pling' * self.strenger


        for i in [Tromme('Tromma'), Gitar('Ukulele', 2), Instrument('Fløyta')]:
            print(i)

  g) Eksamen H2023, oppgave 12a. Klassediagrammet for spillet Manic Mansion
     har en abstrakt klasse SpillObjekt med xPosisjon, yPosisjon og flytt(),
     og subklassene Menneske, Spøkelse, Hindring og Sau. Spillebrett har en
     liste med SpillObjekt-er, med en fylt diamant ved Spillebrett.
     Forklar modellen: hvilke forhold er det, og hvorfor er de valgt?
"""


"""
BOLK B - PSEUDOKODE

  a) Hva skrives ut? Lag sporingstabell.

        SET priser TO [120, 80, 200, 45]
        SET dyreste TO priser[0]
        SET antall TO 0
        FOR hver pris i priser
            IF pris GREATER THAN 100
                INCREMENT antall
            ENDIF
            IF pris GREATER THAN dyreste
                SET dyreste TO pris
            ENDIF
        ENDFOR
        DISPLAY antall, dyreste

  b) Eksamen V2024, oppgave 4. Linjene under skal skrive ut:

        -2 er negativt og partall
        -1 er negativt og oddetall
        0 er null
        1 er positivt og oddetall
        2 er positivt og partall

     Sorter linjene og gi dem innrykk. Alle 18 skal brukes.

        DISPLAY num + " er positivt og partall"
        DISPLAY num + " er positivt og oddetall"
        DISPLAY num + " er negativt og oddetall"
        DISPLAY num + " er negativt og partall"
        IF num % 2 EQUAL TO 0
        FOR hver num LESSER THAN OR EQUAL TO 2
        ELSE
        SET num to -2
        ELSE
        ELSE IF num EQUAL TO 0
        IF num % 2 EQUAL TO 0
        ENDIF
        IF num LESSER THAN 0
        ENDIF
        ENDFOR
        DISPLAY num + " er null"
        ENDIF
        ELSE

  c) Skriv metoden total() i Handlekurv fra gjennomgangen som pseudokode.
"""


"""
BOLK C - FRA KLASSEDIAGRAM TIL KODE

  +----------------------------------+
  |           Forestilling           |
  +----------------------------------+
  | - film: str                      |
  | - seter: int                     |
  | - solgt: int                     |
  +----------------------------------+
  | + selg(antall: int)              |
  | + ledige(): int                  |
  | + er_utsolgt(): bool             |
  +----------------------------------+

  a) Skriv klassen. solgt starter på 0.
  b) selg() skal kaste ValueError hvis antall er 0 eller mindre, eller hvis
     det ikke er nok ledige seter. Meldingen skal si hvor mange som er ledige.
  c) Lag __str__ som viser filmen og hvor mange seter som er ledige.
  d) Skriv et testprogram: en forestilling med 50 seter, selg 48, prøv å selge
     3 og så -1, og vis at begge feilene fanges. Selg så de to siste, og vis
     at forestillingen er utsolgt.
  e) Lag klassen Kino med et navn og en liste med forestillinger, og metoden
     legg_til(forestilling). Hvilket forhold er det mellom Kino og Forestilling?
     Tegn begge klassene med streken mellom.
"""


"""
BOLK D - ARV OG POLYMORFISME

Bruk Ansatt, Fastlonnet og Timelonnet fra gjennomgangen.

  a) Lag Selger, som arver fra Fastlonnet. En selger har i tillegg et salg i
     kroner, og får 5 % av salget i provisjon oppå månedslønna.
     Bruk super() både i __init__ og i lonn().
  b) Lag en liste med to fastlønnede, to timelønnede og to selgere.
     Skriv ut alle med én løkke. Hvilken __str__ blir brukt, og hvorfor?
  c) Finn den som tjener mest, med en løkke.
  d) Hvilket av de fire ordene beskriver at lonn() gir forskjellig svar for
     hver ansatt i løkka? Og at Selger gjenbruker koden i Fastlonnet?
  e) Tegn klassediagrammet for alle fire klassene.
"""


"""
BOLK E - ET HAKK OVER: FRA FIL TIL OBJEKTER

data/ansatte.csv har navn, type, lønn og timer. For de fastlønnede er lonn
månedslønna, og timer er tom. For de timelønnede er lonn timelønna, og timer
er antall timer denne måneden.

  a) Les fila og lag en Fastlonnet eller en Timelonnet for hver linje,
     ut fra type. Legg dem i en liste.
  b) Skriv ut alle, og den totale lønna for måneden.
  c) La brukeren velge en ansatt fra en nummerert meny, og vis lønna.
     Programmet skal ikke krasje om brukeren skriver noe annet enn et tall.
  d) Timer over 150 i måneden er overtid, og gir 50 % tillegg for de timene.
     Endre Timelonnet så overtid regnes med. Lag en testplan med assert for
     149, 150 og 151 timer.
"""
