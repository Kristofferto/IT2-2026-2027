"""
IT2 - DATAANALYSE DER BRUKEREN VELGER
Onsdag uke 47. Alle oppgavene hører til denne økta.

Datasettet ligger i data/friluftsaktiviteter.csv. Det er fra eksamen V2025.
Her er pandas og ferdige funksjoner som sum() og mean() lov.

Rekker du ikke alt: oppgave 1 og 3 er de viktigste.
Oppgave 4 ligger et hakk over eksamen.
"""

"""
1. INPUT SOM IKKE KRASJER

  a) Be brukeren skrive alderen sin, og skriv ut hvor gammel hen er om ti år.
  b) Hva skjer hvis brukeren skriver «sytten»? Hvorfor?
  c) Bruk try/except ValueError, så programmet spør på nytt i stedet for å stoppe.
  d) Programmet skal også spørre på nytt hvis alderen er under 0 eller over 120.
  e) Lag funksjonen les_heltall(tekst, minst, maks). Den skal spørre med tekst
     til brukeren skriver et heltall fra og med minst til og med maks, og
     returnere tallet. Test den med les_heltall('Alder: ', 0, 120).
  f) Skriv les_heltall som pseudokode.
"""


"""
2. MENY

Byene står rett i koden:

  byer = ['Oslo', 'Bergen', 'Trondheim', 'Stavanger', 'Tromsø']
  innbyggere = [717710, 291940, 214565, 149048, 78745]

  a) Vis byene med nummer fra 1, og la brukeren velge én med nummeret.
     Skriv ut hvor mange innbyggere byen har.
  b) Hva skjer hvis brukeren velger 0? Og 6? Sørg for at programmet spør på nytt.
  c) Legg menyen i en løkke, med et ekstra valg «Avslutt».
"""


"""
3. FRILUFTSAKTIVITETER
Eksamen V2025, oppgave 8

Du skal lage et program som leser inn informasjon fra et datasett,
bearbeider og presenterer det. Datasettet inneholder informasjon om
deltakelse i ulike friluftsaktiviteter i forskjellige fylker i Norge
i 2024. Det er 1000 personer fra hvert fylke som har deltatt i denne
undersøkelsen.

  a) Lag et program som leser inn data fra datasettet, lagrer det i egnet
     datastruktur og regner ut totalt antall personer som har deltatt i
     hver aktivitet, på tvers av alle fylker. Programmet skal presentere
     resultatet i et tabelliknende oppsett som viser aktiviteter og totalt
     antall deltakere for hver aktivitet.

  b) Utvid programmet slik at brukeren kan angi eller velge et fylke i
     grensesnittet (f.eks. Oslo). Programmet skal deretter vise alle
     aktivitetene for det valgte fylket i stigende rekkefølge, både som
     antall og som prosentandel.

  c) Utvid programmet til at det kan finne de tre mest populære aktivitetene
     for et valgt fylke og presentere dem i et stolpediagram.

Husk en kommentar øverst i programmet om valgene du har gjort med datasettet,
for eksempel hvordan du kortet ned kolonnenavnene og hvordan du regner prosent.
"""


"""
4. ET HAKK OVER: SAMMENLIGN MED RESTEN AV LANDET

Bygg videre på programmet fra oppgave 3.

  a) Regn ut gjennomsnittet for hver aktivitet over alle fylkene.
     Hint: mean(axis=1), slik som sum(axis=1).
  b) La brukeren velge et fylke. Vis hver aktivitet med fylkets tall,
     snittet og forskjellen, sortert etter forskjellen.
  c) Tegn forskjellen som et liggende stolpediagram (plt.barh).
     Aktiviteter fylket gjør mer enn snittet, skal stikke til høyre.
  d) Lag en hovedmeny med tre valg: «Vis et fylke», «Sammenlign med snittet»
     og «Avslutt». Programmet skal gå til brukeren velger Avslutt.
  e) Oslo ligger over snittet på nesten alt. Betyr det at folk i Oslo
     er mer ute i naturen? Se på tallene for Telemark, og tenk på hva
     «1 000 personer» i overskriften kan bety.
"""
