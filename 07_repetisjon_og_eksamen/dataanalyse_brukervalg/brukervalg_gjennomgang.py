# IT2 - dataanalyse der brukeren velger, onsdag uke 47
# Datasettet er fra eksamen V2025, oppgave 8: friluftsaktiviteter per fylke.
#
# Fila spør etter input. Skriv svarene i terminalen når den spør.

import matplotlib.pyplot as plt
import pandas as pd


# 1. Problemet

# De fire siste eksamenene vil at brukeren skal angi eller velge noe:
#   V2024 oppgave 9    velg «Alle», «Menn» eller «Kvinner»
#   H2024 oppgave 9    velg kolonne og en periode med årstall
#   V2025 oppgave 8    velg et fylke
#   H2025 oppgave 7    velg et fagområde
#
# Et program som alltid viser Oslo, svarer på ett spørsmål.
# Et program der brukeren velger fylke, svarer på fjorten.


# 2. Se på fila først

friluft = pd.read_csv('data/friluftsaktiviteter.csv', sep=';', index_col=0)
print(friluft.columns[0])
print(friluft.shape)

# Semikolon mellom verdiene, og aktiviteten først på hver linje. Derfor
# sep=';' og index_col=0. Fila er utf-8, så encoding trengs ikke.
# 15 aktiviteter og 14 fylker. Men kolonnenavnene er altfor lange.


# 3. Kortere kolonnenavn

fylker = []
for kolonne in friluft.columns:
    deler = kolonne.split(' ')  # ['1', '000', 'personer', '2024', '31', 'Østfold']
    navn = ' '.join(deler[5:])  # alt fra og med plass 5
    fylker.append(navn.split(' - ')[0])  # 'Trøndelag - Trööndelage' blir 'Trøndelag'

friluft.columns = fylker
print(fylker)

# split deler teksten der det står mellomrom. join setter delene sammen igjen.
# deler[5:] tar med alle ordene i 'Møre og Romsdal', ikke bare 'Møre'.
# Kortere navn er ikke bare penere. Det er det brukeren skal skrive.


# 4. Summen for hver aktivitet

totalt = friluft.sum(axis=1)

print(f'{"Aktivitet":<58}{"Totalt":>8}')
for aktivitet in totalt.index:
    print(f'{aktivitet:<58}{totalt[aktivitet]:>8}')

# axis=1 betyr «langs hver rad», altså på tvers av fylkene.
# Uten axis=1 summerer sum() hver kolonne, og vi får én sum per fylke.
# f-strengen med :<58 og :>8 gir en tabell der tallene står under hverandre.
# Det er det eksamen kaller «et tabelliknende oppsett».


# 5. Brukeren skriver et fylke

fylke = input('Skriv et fylke: ')
print(f'Du skrev {fylke!r}')

# input() venter til brukeren trykker Enter, og gir alltid tekst.
# !r viser anførselstegnene, så du ser mellomrom brukeren ikke la merke til.


# 6. Sjekk at fylket finnes

fylke = fylke.strip()
while fylke not in fylker:
    print(f'Finner ikke {fylke!r}. Velg blant: {", ".join(fylker)}')
    fylke = input('Skriv et fylke: ').strip()

print(f'Du valgte {fylke}')

# while gjentar spørsmålet til svaret er gyldig. strip() fjerner mellomrom.
# Uten sjekken krasjer friluft[fylke] med KeyError når noen skriver feil.
# «oslo» med liten o finnes ikke. Det fikser menyen i neste seksjon.


# 7. En meny er tryggere


def velg_fra_meny(valg):
    """Viser valgene med nummer, og returnerer det brukeren velger."""
    for nummer in range(len(valg)):
        print(f'{nummer + 1:>3}. {valg[nummer]}')
    while True:
        try:
            svar = int(input('Velg et nummer: '))
            if 1 <= svar <= len(valg):
                return valg[svar - 1]
            print(f'Velg et tall fra 1 til {len(valg)}.')
        except ValueError:
            print('Skriv et tall.')


fylke = velg_fra_meny(fylker)
print(f'Du valgte {fylke}')

# Brukeren skriver et tall, så skrivefeil i navnet er umulig.
# int('to') gir ValueError, og except spør på nytt i stedet for å krasje.
# Brukeren ser 1 til 14. Lista har plass 0 til 13. Derfor svar - 1.
# Funksjonen virker for alle lister. Den kan du bruke på eksamen.


# 8. Sortere og regne prosent

valgt = friluft[fylke].sort_values()

print(f'{"Aktivitet":<58}{"Antall":>8}{"Prosent":>9}')
for aktivitet in valgt.index:
    antall = valgt[aktivitet]
    prosent = antall / 1000 * 100
    print(f'{aktivitet:<58}{antall:>8}{prosent:>8.1f}%')

# sort_values() sorterer stigende. sort_values(ascending=False) gir synkende.
# Oppgaven sier at 1000 personer fra hvert fylke er spurt.
# Da er prosenten antall / 1000 * 100.
#
# Overskriften i fila sier «1 000 personer». Det kan bety at tallene er
# i tusen. Datasett er ikke alltid tydelige. Skriv antagelsen din i en
# kommentar øverst, slik eksamen ber om, og regn videre.


# 9. De tre største i et stolpediagram

topp3 = friluft[fylke].sort_values(ascending=False).head(3)

plt.bar(topp3.index, topp3)
plt.title(f'De tre mest populære aktivitetene i {fylke}')
plt.xlabel('Aktivitet')
plt.ylabel('Antall personer')
plt.xticks(rotation=15, ha='right')
plt.tight_layout()
plt.show()

# head(3) tar de tre første. Etter synkende sortering er det de tre største.
# Tittelen bruker fylket brukeren valgte, så figuren sier hva den viser.
# ha='right' skyver de lange navnene så de slutter under sin egen stolpe.


# 10. Et program som kan brukes flere ganger

#   SET valg TO ""
#   WHILE valg NOT EQUAL TO "Avslutt"
#       DISPLAY menyen
#       READ valg
#       IF valg EQUAL TO "Vis et fylke"
#           CALL visFylke()
#       ENDIF
#   ENDWHILE

valg = ''
while valg != 'Avslutt':
    valg = velg_fra_meny(['Vis et fylke', 'Avslutt'])
    if valg == 'Vis et fylke':
        fylke = velg_fra_meny(fylker)
        print(friluft[fylke].sort_values(ascending=False).head(3))

# Løkka gjentar menyen til brukeren velger Avslutt.
# Samme velg_fra_meny brukes til begge menyene. Det er gjenbrukbar kode.
