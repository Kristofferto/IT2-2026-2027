"""
IT2 4A - TEGNE MED TKINTER
Mandag uke 49. Alle oppgavene hører til denne økta.

Hver oppgave lager sitt eget vindu. Skriv hver oppgave i sin egen fil,
for eksempel mitt_4A_oppgave1.py, så blir det lettere å kjøre dem.

Rekker du ikke alt: oppgave 1, 4 og 6 er de viktigste.
Oppgave 7 ligger et hakk over, og forbereder uke 50.
"""

"""
1. ET HUS

  a) Lag et vindu med et lerret på 400 × 300 og hvit bakgrunn.
  b) Tegn et hus: en firkant til veggen og en trekant til taket med create_polygon.
  c) Tegn en dør og to vinduer.
  d) Tegn en sol oppe i hjørnet med tegn_sirkel fra gjennomgangen.
"""

"""
2. DET NORSKE FLAGGET

Flagget er 22 enheter bredt og 16 høyt. Fra venstre er det 6 rødt, 1 hvitt,
2 blått, 1 hvitt og 12 rødt. Ovenfra er det 6 rødt, 1 hvitt, 2 blått,
1 hvitt og 6 rødt.

  a) Tegn flagget med 20 piksler per enhet, altså 440 × 320 piksler.
  b) Endre tallet 20 til 10. Blir flagget riktig fortsatt? Hvis ikke, hvorfor?
"""

"""
3. OL-RINGENE

Fem ringer, tre øverst og to nederst, i blått, svart, rødt, gult og grønt.

  a) Tegn ringene med create_oval, uten fyll og med width=6.
     Hint: fill='' gir ingen farge inni, og outline gir fargen på ringen.
  b) Bruk en løkke og to lister, én med x og én med farger, så du bare
     skriver create_oval én gang.
"""

"""
4. RUTENETT MED FUNKSJON

  a) Skriv funksjonen tegn_rutenett(lerret, rader, kolonner, str), som
     tegner et rutenett med rader × kolonner ruter, hver på str piksler.
  b) Tegn et rutenett på 8 × 12 ruter på 40 piksler.
  c) Gi rutene farge etter (rad + kol) % 3: 0 er rød, 1 er gul og 2 er blå.
  d) Hva skjer hvis du bytter om rad og kol når du regner ut x og y?
     Prøv med et rutenett som ikke er kvadratisk, og forklar.
"""

"""
5. KART FRA EN LISTE

  kart = [
      [0, 0, 1, 1, 0, 0, 0],
      [0, 1, 1, 2, 1, 0, 0],
      [0, 1, 2, 2, 1, 1, 0],
      [0, 0, 1, 1, 1, 0, 0],
      [0, 0, 0, 0, 0, 0, 0],
  ]

0 er vann, 1 er skog og 2 er fjell.

  a) Tegn kartet med én farge per tall.
  b) Tell hvor mange ruter det er av hver type, med løkker.
  c) Skriv antallet under kartet med create_text.
"""

"""
6. EKSAMEN V2025, OPPGAVE 9: STARTEN PÅ EN SKOG

Simuleringen starter med et tomt rutenett, og hver celle kan bli et tre.

  a) Tegn et rutenett på 40 × 40 ruter på 12 piksler, der hver rute blir
     et tre med 30 % sannsynlighet.
  b) Lagre skogen i en liste med lister, med True for tre og False for tom,
     før du tegner. Tegn så fra lista.
  c) Tell trærne og skriv antallet i tittelen på vinduet.
  d) Skriv b) som pseudokode.
"""

"""
7. ET HAKK OVER: RUTER SOM OBJEKTER

  a) Lag klassen Rute med rad, kol og farge, og en metode tegn(lerret, str)
     som tegner ruta på riktig plass.
  b) Lag et rutenett med Rute-objekter i en liste med lister, og tegn alle
     med to løkker.
  c) Gi Rute en metode er_nabo(annen), som returnerer True hvis to ruter
     ligger rett ved siden av hverandre, også på skrå.
  d) Tegn klassediagrammet. Hvorfor er det lurt at hver rute vet hvor den er?
"""
