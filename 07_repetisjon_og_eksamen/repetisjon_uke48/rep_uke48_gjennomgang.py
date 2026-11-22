# IT2 - repetisjon av kapittel 2, onsdag uke 48
# Heldagsprøve fredag 11.12, på fagdagen. En typisk oppgave av hver type fra kapittel 2.
# Del 1 er uten å kjøre kode, del 2 er programmering. Akkurat som eksamen.


# 1. De fire ordene: hvilket spør de etter?

# Se etter nøkkelordet i spørsmålet:
#
#   «gjenbruk», «bygger på», «arver»                 arv
#   «samme metodenavn», «riktig variant kalles»     polymorfisme
#   «beskytte dataene», «bare gjennom metodene»     innkapsling
#   «skjule detaljene», «grensesnitt»               abstraksjon
#
# Eksamen V2025, oppgave 4: «å skille grensesnittet til en klasse fra de
# interne detaljene» er abstraksjon. Grensesnittet er metodene du kaller.
#
# Subklassen er en SPESIALISERING av superklassen.
# Superklassen er en GENERALISERING av subklassene.


# 2. De fem forholdene: still ett spørsmål om gangen

#   Arver B fra A? «B er en A»                       generalisering
#   Lages B inne i A, og dør B med A?                komposisjon
#   Har A en samling B-er som kommer utenfra?        aggregering
#   Har A en B som attributt, eller kjenner den?     assosiasjon
#   Brukes B bare som parameter i én metode?         avhengighet
#
# Spør i den rekkefølgen. Første ja er svaret.


class Vare:
    def __init__(self, navn, pris):
        self.navn = navn
        self.pris = pris


class Handlekurv:
    def __init__(self):
        self._varer = []  # varer kommer utenfra: aggregering

    def legg_til(self, vare):
        self._varer.append(vare)

    def total(self):
        summen = 0
        for vare in self._varer:
            summen += vare.pris
        return summen


melk = Vare('Melk', 24.90)
kurv = Handlekurv()
kurv.legg_til(melk)
kurv.legg_til(Vare('Brød', 39.90))
print(f'{kurv.total():.2f}')

# Melka lages utenfor kurven og finnes videre om kurven forsvinner.
# Derfor aggregering, ikke komposisjon.


# 3. Hva skrives ut? Følg objektet, ikke klassen


class Ansatt:
    def __init__(self, navn):
        self.navn = navn

    def lonn(self):
        return 0

    def __str__(self):
        return f'{self.navn}: {self.lonn()} kr'


class Fastlonnet(Ansatt):
    def __init__(self, navn, maanedslonn):
        super().__init__(navn)
        self.maanedslonn = maanedslonn

    def lonn(self):
        return self.maanedslonn


class Timelonnet(Ansatt):
    def __init__(self, navn, timelonn, timer):
        super().__init__(navn)
        self.timelonn = timelonn
        self.timer = timer

    def lonn(self):
        return self.timelonn * self.timer


ansatte = [Fastlonnet('Kari', 52000), Timelonnet('Ola', 210, 40), Ansatt('Per')]
for ansatt in ansatte:
    print(ansatt)

# __str__ står bare i Ansatt, men self.lonn() kaller lonn til OBJEKTET.
# Kari er Fastlonnet, så hennes lonn gir 52000. Ola får 210 * 40 = 8400.
# Per er bare Ansatt, og får 0.
# Det er polymorfisme, og det er det «hva skrives ut»-oppgavene tester.


# 4. Pseudokode med objekter

#   FUNCTION totalLonn(ansatte)
#       SET sum TO 0
#       FOR hver ansatt i ansatte
#           SET sum TO sum + ansatt.lonn()
#       ENDFOR
#       RETURN sum
#   ENDFUNCTION


def total_lonn(ansatte):
    summen = 0
    for ansatt in ansatte:
        summen += ansatt.lonn()
    return summen


print(total_lonn(ansatte))

# ansatt.lonn() i pseudokoden er det samme som i Python.
# Løkka trenger ikke vite hvilken type ansatt det er. Det er poenget.


# 5. Fra klassediagram til kode, med testprogram og unntak

#   +--------------------------------+
#   |          Parkeringshus         |
#   +--------------------------------+
#   | - plasser: int                 |
#   | - biler: list                  |
#   +--------------------------------+
#   | + parker(regnr: str)           |
#   | + kjor_ut(regnr: str)          |
#   | + ledige(): int                |
#   +--------------------------------+


class Parkeringshus:
    """Et parkeringshus med et fast antall plasser."""

    def __init__(self, plasser):
        self._plasser = plasser
        self._biler = []

    def parker(self, regnr):
        if self.ledige() == 0:
            raise ValueError('Parkeringshuset er fullt.')
        if regnr in self._biler:
            raise ValueError(f'{regnr} står allerede her.')
        self._biler.append(regnr)

    def kjor_ut(self, regnr):
        if regnr not in self._biler:
            raise ValueError(f'{regnr} står ikke her.')
        self._biler.remove(regnr)

    def ledige(self):
        return self._plasser - len(self._biler)


# Testprogram
hus = Parkeringshus(2)
hus.parker('EL12345')
hus.parker('AB98765')
print(f'Ledige plasser: {hus.ledige()}')  # 0

for handling, regnr in [('inn', 'XY11111'), ('ut', 'ZZ00000'), ('ut', 'EL12345')]:
    try:
        if handling == 'inn':
            hus.parker(regnr)
        else:
            hus.kjor_ut(regnr)
        print(f'{handling} {regnr}: ok')
    except ValueError as feil:
        print(f'{handling} {regnr}: {feil}')

print(f'Ledige plasser: {hus.ledige()}')  # 1

# Et godt testprogram viser tre ting:
#   at det vanlige virker
#   at hver feil blir fanget, med en melding som sier hva som var galt
#   at objektet er i orden etter en feil
# remove og in er nytt for noen: in sjekker om noe er i lista, remove tar det bort.


# 6. Sjekkliste før prøven

# Del 1, uten PC:
#   [ ] Jeg vet hva arv, polymorfisme, innkapsling og abstraksjon betyr
#   [ ] Jeg kan skille de fem forholdene, og tegne dem
#   [ ] Jeg kan følge et objekt med arv og si hva som skrives ut
#   [ ] Jeg kan lage en sporingstabell for pseudokode
#   [ ] Jeg kan tegne et klassediagram med pluss, minus og typer
#
# Del 2, programmering:
#   [ ] Jeg kan skrive en klasse fra et klassediagram
#   [ ] Jeg kan kaste ValueError og fange den i et testprogram
#   [ ] Jeg kan lage en subklasse med super().__init__ og overstyre en metode
#   [ ] Jeg kan lage objekter fra en fil og lete i lista med en løkke
#   [ ] Jeg kan lage en testplan med grenseverdier
