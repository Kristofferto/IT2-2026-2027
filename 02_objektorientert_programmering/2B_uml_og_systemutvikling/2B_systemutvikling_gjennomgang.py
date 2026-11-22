# IT2 2B - systemutvikling, mandag uke 48
# Hvordan et program blir til når kunden ikke vet helt hva hen vil,
# og flere skal skrive koden sammen.


# 1. Problemet

# Et program for én time er lett: du vet hva det skal gjøre, og du skriver det.
# Et ekte program er annerledes:
#   kunden vet ikke helt hva hen vil før hen ser noe
#   kravene endrer seg underveis
#   flere personer skriver i de samme filene
#   en feil som oppdages sent, er dyr å rette
#
# Systemutvikling er måten et team planlegger, lager, tester og leverer på.
# Det finnes to hovedmåter.


# 2. Fossefallsmodellen

#   krav -> design -> koding -> testing -> levering -> vedlikehold
#
# Hvert steg gjøres ferdig før neste starter, som vann som renner nedover.
# Kravene skrives først, og så lages hele programmet.
#
# Fordel: god oversikt og god dokumentasjon. Passer når kravene står fast,
#         for eksempel styringen til en bro eller medisinsk utstyr.
# Ulempe: kunden ser programmet først helt til slutt. Er et krav misforstått,
#         oppdages det sent, og da er det dyrt å rette.


# 3. Smidig utvikling og scrum

# Smidig betyr at programmet lages i små biter som leveres ofte.
# Kunden ser noe som virker etter et par uker, og kan si fra tidlig.
#
# Scrum er den mest brukte smidige metoden:
#
#   produktkø         lista over alt programmet skal kunne, viktigst øverst
#   sprint            en periode på én til fire uker der teamet lager noen
#                     av punktene fra produktkøen
#   sprintplanlegging teamet velger hva de skal lage i denne sprinten
#   daglig standup    femten minutter hver dag: hva gjorde jeg i går,
#                     hva gjør jeg i dag, hva stopper meg
#   sprintgjennomgang teamet viser kunden det som virker
#   retrospektiv      hva gikk bra, hva gikk dårlig, hva gjør vi annerledes
#
# Rollene:
#   produkteier       bestemmer hva som er viktigst i produktkøen
#   scrum-master      passer på at teamet følger metoden og ikke blir stoppet
#   utviklingsteamet  lager programmet
#
# Kanban er en enklere smidig metode: en tavle med kolonnene
# «Å gjøre», «Pågår» og «Ferdig», og ingen sprinter.


# 4. Brukerhistorier

# Et punkt i produktkøen skrives som en brukerhistorie:
#
#   Som <hvem> vil jeg <hva>, slik at <hvorfor>.
#
#   Som kunde vil jeg få riktig billettpris ut fra alderen min,
#   slik at jeg ikke betaler for mye.
#
# Til hver historie hører akseptansekriterier, altså når den er ferdig:
#   barn til og med 15 år betaler 30 kr
#   voksne betaler 50 kr
#   fra 67 år betaler man 35 kr
#
# Akseptansekriteriene blir til tester. Det er hele poenget.


# 5. Sprint 1: billettautomaten

#   +-----------------------------+
#   |       Billettautomat        |
#   +-----------------------------+
#   | - solgt: int                |
#   +-----------------------------+
#   | + pris(alder: int): int     |
#   | + selg(alder: int): int     |
#   +-----------------------------+


class Billettautomat:
    """En automat som selger billetter med pris etter alder."""

    def __init__(self):
        self._solgt = 0

    def pris(self, alder):
        """Returnerer prisen for en kjøper med denne alderen."""
        if alder <= 15:
            return 30
        elif alder >= 67:
            return 35
        else:
            return 50

    def selg(self, alder):
        """Selger en billett og returnerer prisen."""
        self._solgt += 1
        return self.pris(alder)


automat = Billettautomat()
print(automat.selg(12), automat.selg(40), automat.selg(70))

# Prisreglene er fra eksamen H2023, oppgave 5, som ba om et flytskjema.
# Flytskjemaet fra uke 47 er designet. Klassen er koden.


# 6. Testplan

# En testplan sier hva som skal testes, før man tester.
# Eksamen V2023, oppgave 6 ga en slik tabell:
#
#   Test   Input   Forventet   Faktisk
#   1      12      30
#   2      15      30          grenseverdi
#   3      16      50          grenseverdi
#   4      40      50
#   5      66      50          grenseverdi
#   6      67      35          grenseverdi
#   7      90      35
#
# Grenseverdiene er der svaret skifter. Der gjemmer feilene seg,
# for eksempel < i stedet for <=. Test alltid begge sider av en grense.

testplan = [(12, 30), (15, 30), (16, 50), (40, 50), (66, 50), (67, 35), (90, 35)]

for alder, forventet in testplan:
    faktisk = automat.pris(alder)
    assert faktisk == forventet, f'Alder {alder}: fikk {faktisk}, ventet {forventet}'
print('Alle testene i sprint 1 består')

# assert fra MiniOlympiaden. Testplanen er en liste, så den kan kjøres
# på nytt hver gang koden endres. Det er en automatisk test.


# 7. Sprint 2: nye krav

# Kunden så sprint 1 og ville ha mer:
#   Som student vil jeg få 25 % rabatt, slik at jeg har råd til å reise.
#   Som eier vil jeg at ugyldig alder gir en feilmelding,
#   slik at automaten ikke selger billetter med feil pris.


class Billettautomat2(Billettautomat):
    """Billettautomaten fra sprint 1, med studentrabatt og sjekk av alder."""

    def pris(self, alder, student=False):
        if alder < 0 or alder > 120:
            raise ValueError(f'Ugyldig alder: {alder}')
        pris = super().pris(alder)
        if student:
            pris = pris * 0.75
        return pris


automat2 = Billettautomat2()

for alder, forventet in testplan:  # de gamle testene
    assert automat2.pris(alder) == forventet
assert automat2.pris(20, student=True) == 37.5  # de nye testene
try:
    automat2.pris(-1)
    assert False, 'Alder -1 skulle gitt ValueError'
except ValueError:
    pass
print('Alle testene i sprint 2 består, også de fra sprint 1')

# De gamle testene kjøres på nytt. Det heter regresjonstesting:
# nye funksjoner skal ikke ødelegge det som virket.
# Arv gjør at sprint 2 gjenbruker alt fra sprint 1 og bare legger til.
# I et ekte prosjekt hadde vi endret klassen. Her ser du begge versjonene.


# 8. Versjonskontroll med git

# Uten versjonskontroll:
#   prosjekt.py, prosjekt_v2.py, prosjekt_endelig.py, prosjekt_endelig_FERDIG.py
#   og to personer som har endret samme fil, hver på sin PC.
#
# git husker alle versjonene av alle filene, og hvem som endret hva:
#
#   repo          mappa med prosjektet, og hele historikken
#   commit        et lagret øyeblikksbilde av filene, med en melding
#                 som sier hva som ble endret
#   gren          en egen kopi av prosjektet der du kan prøve noe nytt
#                 uten å ødelegge hovedversjonen (branch)
#   merge         å slå sammen en gren med hovedversjonen
#   konflikt      to personer har endret samme linje. git spør hvem som vinner
#   klone         å laste ned et repo med hele historikken
#   GitHub        et nettsted som lagrer git-repoer, så teamet kan dele dem
#   pull request  en forespørsel om å få en gren merget, så andre kan se
#                 over koden først
#
# Elevrepoet til faget ligger på GitHub. Trykk på «commits» der,
# så ser du hver gang en uke ble lagt ut, og hvilke filer som kom med.


# 9. Hvilken metode når?

#   Kravene står fast, og feil er farlige        fossefall
#   Kravene vil endre seg, og kunden vil se noe  smidig, scrum
#   Lite team, jevn strøm av oppgaver            kanban
#
# I praksis blander mange: kravene skrives grundig først,
# og selve programmet lages i sprinter.
