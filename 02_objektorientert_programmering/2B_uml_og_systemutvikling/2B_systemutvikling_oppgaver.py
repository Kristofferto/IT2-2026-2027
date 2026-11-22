"""
IT2 2B - SYSTEMUTVIKLING
Mandag uke 48. Alle oppgavene hører til denne økta.

Oppgave 1, 2 og 6 svarer du på i kommentarer.
Oppgave 3, 4 og 5 er kode.

Rekker du ikke alt: oppgave 1, 3 og 5 er de viktigste.
Oppgave 7 ligger et hakk over eksamen, og gjøres i par.
"""

"""
1. FOSSEFALL ELLER SMIDIG?

Velg fossefall eller smidig for hvert prosjekt, og begrunn med to setninger.

  a) Programvaren i en insulinpumpe. Den skal godkjennes før den tas i bruk,
     og en feil kan skade pasienten.
  b) Elevrådet vil ha en app for billetter til skoleballet. De er ikke helt
     sikre på hva den skal kunne, men ballet er om seks uker.
  c) Et spill der utviklerne vil teste nye baner på spillerne hver måned.
  d) Hva er den største ulempen med fossefall for prosjektet i b)?
"""


"""
2. BRUKERHISTORIER

Biblioteket fra eksamen V2025, oppgave 6, har klassene Bok og Laaner.

  a) Skriv tre brukerhistorier for et nytt bibliotekprogram: én for en
     låner, én for en bibliotekar og én for lederen av biblioteket.
     Bruk formen «Som … vil jeg …, slik at …».
  b) Skriv to akseptansekriterier til hver historie.
  c) Sett historiene i rekkefølge i en produktkø, med den viktigste øverst.
     Hvilken ville du laget i første sprint, og hvorfor?
"""


"""
3. TESTPLAN OG LOGISKE FEIL
Eksamen V2023, oppgave 6

Brukeren skal skrive en poengsum fra og med 0 til og med 100, og programmet
skal skrive ut karakteren:

  under 50                          «Ikke bestått»
  fra og med 50 til og med 69       «Bestått»
  fra og med 70 til og med 89       «Godt bestått»
  90 eller høyere                   «Meget godt bestått»
  under 0 eller over 100            «Ikke gyldig poengsum!»

Et forslag til programmet, som pseudokode:

  PRINT "Skriv inn poengsummen din:"
  READ poengsum
  IF poengsum LESSER THAN 50
      PRINT "Ikke bestått"
  ELSE IF poengsum GREATER THAN 50 AND poengsum LESSER THAN 69
      PRINT "Bestått"
  ELSE IF poengsum GREATER THAN 70 AND poengsum LESSER THAN 89
      PRINT "Godt bestått"
  ELSE IF poengsum GREATER THAN 90 AND poengsum LESSER THAN 100
      PRINT "Meget godt bestått"
  ELSE
      PRINT "Ikke gyldig poengsum!"
  ENDIF

Testplanen:

  Test  Input  Forventet               Faktisk
  1     30     Ikke bestått
  2     65     Bestått
  3     82     Godt bestått
  4     97     Meget godt bestått
  5     102    Ikke gyldig poengsum!
  6     0      Ikke bestått
  7     50     Bestått
  8     69     Bestått
  9     70     Godt bestått
  10    89     Godt bestått
  11    90     Meget godt bestått
  12    100    Meget godt bestått
  13    -1     Ikke gyldig poengsum!

  a) Skriv pseudokoden som en Python-funksjon karakter(poengsum) som
     returnerer teksten, akkurat slik den står, med feilene. Kjør
     testplanen, og fyll inn kolonnen Faktisk.
  b) Hvilke tester feiler? Finn de logiske feilene i pseudokoden, og forklar dem.
  c) Rett funksjonen, og kjør testplanen med assert til alle består.
"""


"""
4. TESTPLAN FOR EN KLASSE

Klassen Konto har eier og _saldo. sett_inn og ta_ut skal kaste ValueError
ved negativt beløp, og ta_ut også når det ikke er dekning.

  a) Skriv klassen, eller kopier den fra README-en til kapittel 2.
  b) Lag en testplan med minst åtte tester som tabell i en kommentar:
     test, hva som gjøres, forventet resultat. Ta med grenseverdier:
     ta ut akkurat hele saldoen, og ta ut én krone for mye.
  c) Skriv testplanen som assert-er, og kjør den.
  d) Lag en feil med vilje i ta_ut, for eksempel > i stedet for >=.
     Fanger testene dine feilen? Hvis ikke, mangler testplanen en grenseverdi.
"""


"""
5. TO SPRINTER

Sprint 1: billettautomaten fra gjennomgangen. Barn til og med 15 år 30 kr,
voksne 50 kr, fra 67 år 35 kr.

  a) Skriv klassen Billettautomat med metoden pris(alder), og en testplan
     med assert som tester alle grenseverdiene.

Sprint 2: kunden har sett sprint 1, og produktkøen har fått tre nye historier:

  - Som student vil jeg få 25 % rabatt, slik at jeg har råd til å reise.
  - Som forelder vil jeg kjøpe familiebillett for to voksne og inntil tre barn
    til 120 kr, slik at det blir billigere for oss.
  - Som eier vil jeg at alder under 0 eller over 120 gir ValueError,
    slik at automaten ikke selger billetter med feil pris.

  b) Lag akseptansekriterier for hver historie som assert-er, før du skriver koden.
  c) Utvid klassen. Alle testene fra sprint 1 skal fortsatt bestå.
  d) Hva heter det å kjøre de gamle testene på nytt, og hvorfor er det lurt?
"""


"""
6. GIT

  a) Forklar med egne ord: repo, commit, gren, merge og konflikt.
  b) Hvorfor er en commit-melding som «endringer» dårlig?
     Skriv en bedre melding for endringen du gjorde i oppgave 5c.
  c) To elever i et team endrer samme linje i samme fil. Hva skjer når
     de skal slå sammen arbeidet sitt med git? Hva må de gjøre?
  d) Åpne elevrepoet IT2-2026-2027 på github.com og trykk på commits.
     Hva er den siste commit-meldingen, og hvilke filer kom med da?
"""


"""
7. ET HAKK OVER: EN SPRINT I PAR

Dere skal lage spillet «Gjett tallet» fra uke 47 som et lite scrum-prosjekt.
Én er produkteier, den andre er utvikler. Bytt etter sprint 1.

  a) Produkteieren skriver en produktkø med minst fem brukerhistorier,
     for eksempel antall forsøk, vanskelighetsgrad, rekord og et nytt spill.
  b) Sprint 1, 20 minutter: velg de to viktigste historiene. Skriv tester
     først, så koden. Vis produkteieren det som virker.
  c) Sprint 2, 20 minutter: bytt roller og ta de to neste.
  d) Retrospektiv: skriv tre linjer i en kommentar. Hva gikk bra, hva gikk
     dårlig, og hva ville dere gjort annerledes?
  e) Tegn klassediagrammet for programmet slik det ble.
"""
