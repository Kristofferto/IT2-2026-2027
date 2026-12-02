# Oppgave 8 – Dataanalyse (anbefalt tid 40 minutter)
#
# Bruk data/strompris.csv. Åpne fila i VS Code og se på den før du leser den inn.
# Her er ferdige funksjoner i pandas lov.

import matplotlib.pyplot as plt
import pandas as pd


# a) Les fila med pd.read_csv, slik at prisene blir tall. Skriv en kommentar til hver
#    innstilling du bruker, som sier hvorfor den trengs.


# RESERVEDATA. Får du ikke til a), fjern # foran alle linjene fra rader til strom.
# Merk linjene og trykk Ctrl+K og så Ctrl+U. Da kan du gjøre b) til f) likevel.
# Kolonnene heter som i fila.
# rader = [
#     ('2012K1', 42, 45.6, 87.6, 87.6, 0),
#     ('2012K2', 31.8, 45.6, 77.4, 77.4, 0),
#     ('2012K3', 24.3, 45.4, 69.7, 69.7, 0),
#     ('2012K4', 37.1, 46, 83.1, 83.1, 0),
#     ('2013K1', 42.6, 46, 88.6, 88.6, 0),
#     ('2013K2', 42.2, 45.9, 88.1, 88.1, 0),
#     ('2013K3', 40.6, 45.9, 86.5, 86.5, 0),
#     ('2013K4', 43.4, 45.9, 89.3, 89.3, 0),
#     ('2014K1', 38.4, 46.4, 84.8, 84.8, 0),
#     ('2014K2', 32.5, 46.4, 78.9, 78.9, 0),
#     ('2014K3', 38.5, 46.4, 84.9, 84.9, 0),
#     ('2014K4', 38.7, 46.4, 85.1, 85.1, 0),
#     ('2015K1', 38.1, 49.3, 87.4, 87.4, 0),
#     ('2015K2', 31.7, 49.3, 81, 81, 0),
#     ('2015K3', 24.4, 49.5, 73.9, 73.9, 0),
#     ('2015K4', 31.6, 49.5, 81.1, 81.1, 0),
#     ('2016K1', 35, 52.4, 87.4, 87.4, 0),
#     ('2016K2', 35.1, 53.3, 88.4, 88.4, 0),
#     ('2016K3', 37.2, 53.3, 90.5, 90.5, 0),
#     ('2016K4', 45.8, 54.6, 100.4, 100.4, 0),
#     ('2017K1', 41.9, 54.6, 96.5, 96.5, 0),
#     ('2017K2', 40.4, 54.6, 95, 95, 0),
#     ('2017K3', 40.6, 54.6, 95.2, 95.2, 0),
#     ('2017K4', 43.8, 54.6, 98.4, 98.4, 0),
#     ('2018K1', 51.8, 54.6, 106.4, 106.4, 0),
#     ('2018K2', 54.4, 55.9, 110.3, 110.3, 0),
#     ('2018K3', 67.5, 55.9, 123.4, 123.4, 0),
#     ('2018K4', 66.9, 56.5, 123.4, 123.4, 0),
#     ('2019K1', 67.4, 56.9, 124.3, 124.3, 0),
#     ('2019K2', 55.7, 56.9, 112.6, 112.6, 0),
#     ('2019K3', 51.9, 56.9, 108.8, 108.8, 0),
#     ('2019K4', 57.2, 55.1, 112.3, 112.3, 0),
#     ('2020K1', 32.7, 55.1, 87.8, 87.8, 0),
#     ('2020K2', 18.2, 54.6, 72.8, 72.8, 0),
#     ('2020K3', 17.6, 55.3, 72.9, 72.9, 0),
#     ('2020K4', 27.1, 55.3, 82.4, 82.4, 0),
#     ('2021K1', 65.3, 54.7, 120, 120, 0),
#     ('2021K2', 62.2, 53.9, 116.1, 116.1, 0),
#     ('2021K3', 93.1, 53.9, 147, 147, 0),
#     ('2021K4', 132, 54.6, 186.6, 164.8, 21.8),
#     ('2022K1', 143.1, 45.7, 188.8, 133.5, 55.3),
#     ('2022K2', 151.6, 53.7, 205.3, 137.3, 68),
#     ('2022K3', 261.6, 56, 317.6, 141.5, 176.1),
#     ('2022K4', 207, 57.9, 264.9, 162.2, 102.7),
#     ('2023K1', 134.8, 47.5, 182.3, 143.8, 38.6),
#     ('2023K2', 103.2, 56.9, 160.1, 143.5, 16.5),
#     ('2023K3', 51.5, 63.4, 114.9, 113.9, 1),
#     ('2023K4', 103.3, 59.6, 162.9, 136.2, 26.6),
#     ('2024K1', 96.4, 52.2, 148.6, 137.5, 11.1),
#     ('2024K2', 67.9, 62.5, 130.4, 127.6, 2.7),
#     ('2024K3', 43, 69.4, 112.4, 112.3, 0.2),
#     ('2024K4', 66.5, 68.2, 134.7, 124.4, 10.3),
#     ('2025K1', 83.1, 56.1, 139.2, 122.5, 16.7),
#     ('2025K2', 66.1, 64.9, 131, 126.2, 4.8),
#     ('2025K3', 69.3, 70, 139.3, 132.3, 7),
#     ('2025K4', 93.7, 59.1, 152.8, 123.6, 29.2),
#     ('2026K1', 145.8, 49.3, 195.1, 122, 73.1),
#     ('2026K2', 122.3, 50.9, 173.2, 117.9, 55.3),
#     ('2026K3', 142.9, 58.7, 201.6, 123.4, 78.2),
# ]
# strom = pd.DataFrame(
#     rader,
#     columns=[
#         'kvartal',
#         'Kraftpris inkl. mva (øre/kWh)',
#         'Nettleie inkl. avgifter (øre/kWh)',
#         'Kraft og nett i alt inkl. avgifter (øre/kWh)',
#         'Kraft og nett i alt inkl. avgifter fratrukket støtte fra myndighetene (øre/kWh)',
#         'Støtte fra myndighetene (øre/kWh)',
#     ],
# )


# b) Gi kolonnene de korte navnene kvartal, kraftpris, nettleie, i_alt, etter_stotte
#    og stotte.


# c) Skriv ut en tabell med de fem kvartalene da prisen i alt var høyest, med
#    kraftpris, nettleie og pris i alt, sortert fra dyrest.


# d) La brukeren velge et år fra en nummerert meny. Programmet skal ikke krasje hvis
#    brukeren skriver noe som ikke er et tall, eller et tall utenfor menyen.


# e) Tegn et søylediagram over prisen i alt og prisen etter støtte for kvartalene i året
#    brukeren valgte. Tittelen skal si hvilket år figuren viser.


# f) Regn ut gjennomsnittet av prisen i alt for hvert år. Skriv i en kommentar hvilket år
#    som var dyrest og billigst, fra hvilket kvartal myndighetene ga strømstøtte, og
#    hvorfor snittet for 2026 ikke kan sammenlignes rett med de andre årene.
