# IT2 4A - tegne med tkinter
# Hver seksjon åpner sitt eget vindu. Lukk vinduet, så kommer neste seksjon.

import random
import tkinter as tk


# 1. Problemet

# matplotlib tegner en figur én gang. Et spill eller en simulering må tegne
# på nytt mange ganger i sekundet, og reagere på taster og klikk.
# Til det trenger vi et vindu vi kan tegne fritt i. tkinter følger med Python.


# 2. Et vindu med et lerret

vindu = tk.Tk()
vindu.title('Seksjon 2: et vindu')

lerret = tk.Canvas(vindu, width=400, height=300, bg='white')
lerret.pack()

lerret.create_rectangle(50, 50, 150, 100, fill='steelblue')

vindu.mainloop()

# tk.Tk() lager vinduet. Canvas er lerretet vi tegner på, 400 × 300 piksler.
# pack() legger lerretet inn i vinduet. Uten den er vinduet tomt.
# mainloop() holder vinduet åpent og står alltid sist.
# Programmet fortsetter først når vinduet lukkes.


# 3. Koordinatene

vindu = tk.Tk()
vindu.title('Seksjon 3: koordinater')
lerret = tk.Canvas(vindu, width=400, height=300, bg='white')
lerret.pack()

lerret.create_text(5, 5, text='(0, 0)', anchor='nw')
lerret.create_text(395, 5, text='(400, 0)', anchor='ne')
lerret.create_text(5, 295, text='(0, 300)', anchor='sw')
lerret.create_text(395, 295, text='(400, 300)', anchor='se')
lerret.create_oval(195, 145, 205, 155, fill='red')
lerret.create_text(200, 165, text='(200, 150)')

vindu.mainloop()

# Origo er øverst til venstre. x øker mot høyre, og y øker NEDOVER.
# Det er motsatt av matematikken. Vil du flytte noe opp, trekker du fra y.
# anchor sier hvilket hjørne av teksten som skal stå i punktet: nw er nordvest.


# 4. Figurene

vindu = tk.Tk()
vindu.title('Seksjon 4: figurer')
lerret = tk.Canvas(vindu, width=400, height=300, bg='white')
lerret.pack()

lerret.create_rectangle(20, 20, 120, 80, fill='green', outline='black', width=3)
lerret.create_oval(150, 20, 250, 80, fill='gold')
lerret.create_line(280, 20, 380, 80, width=4, fill='purple')
lerret.create_polygon(70, 120, 20, 200, 120, 200, fill='orange')
lerret.create_text(250, 160, text='Hei, tkinter!', font=('Arial', 20))

vindu.mainloop()

# rectangle og oval tar to hjørner: øverst til venstre og nederst til høyre.
# oval tegner ellipsen som passer inne i den boksen.
# polygon tar så mange punkter du vil, og trekker en strek mellom dem.
# fill er fargen inni, outline er kanten, width er tykkelsen på streken.


# 5. En sirkel med sentrum og radius


def tegn_sirkel(lerret, x, y, r, farge):
    """Tegner en sirkel med sentrum i (x, y) og radius r."""
    lerret.create_oval(x - r, y - r, x + r, y + r, fill=farge)


vindu = tk.Tk()
vindu.title('Seksjon 5: sirkler')
lerret = tk.Canvas(vindu, width=400, height=300, bg='white')
lerret.pack()

tegn_sirkel(lerret, 200, 150, 100, 'lightblue')
tegn_sirkel(lerret, 200, 150, 50, 'steelblue')
tegn_sirkel(lerret, 200, 150, 10, 'navy')

vindu.mainloop()

# Vi tenker i sentrum og radius, men create_oval vil ha hjørnene.
# Funksjonen regner om én gang, så slipper vi å gjøre det hver gang.


# 6. Løkker tegner mange

vindu = tk.Tk()
vindu.title('Seksjon 6: ti sirkler')
lerret = tk.Canvas(vindu, width=440, height=100, bg='white')
lerret.pack()

for i in range(10):
    x = 40 + i * 40
    tegn_sirkel(lerret, x, 50, 15, 'tomato')

vindu.mainloop()

# Avstanden mellom sentrene er 40 piksler. i = 0 gir x = 40, i = 9 gir x = 400.


# 7. Rutenett med to løkker

STR = 30  # størrelsen på én rute

vindu = tk.Tk()
vindu.title('Seksjon 7: rutenett')
lerret = tk.Canvas(vindu, width=10 * STR, height=6 * STR, bg='white')
lerret.pack()

for rad in range(6):
    for kol in range(10):
        x = kol * STR
        y = rad * STR
        lerret.create_rectangle(x, y, x + STR, y + STR, fill='lightgreen', outline='gray')

vindu.mainloop()

# Den ytre løkka går gjennom radene, den indre gjennom kolonnene.
# Kolonnen gir x, og raden gir y. Det er lett å bytte om.
#
#   FOR hver rad fra 0 til 5
#       FOR hver kolonne fra 0 til 9
#           SET x TO kolonne * STR
#           SET y TO rad * STR
#           tegn en rute i (x, y)
#       ENDFOR
#   ENDFOR


# 8. Et kart fra en liste med lister

kart = [
    [0, 0, 0, 0, 0, 0, 0, 0],
    [0, 1, 1, 0, 0, 1, 0, 0],
    [0, 1, 2, 1, 0, 1, 1, 0],
    [0, 1, 1, 1, 0, 0, 1, 0],
    [0, 0, 0, 0, 0, 0, 0, 0],
]
farger = ['steelblue', 'forestgreen', 'gray']  # 0 vann, 1 skog, 2 fjell

vindu = tk.Tk()
vindu.title('Seksjon 8: kart')
lerret = tk.Canvas(vindu, width=8 * STR, height=5 * STR)
lerret.pack()

for rad in range(len(kart)):
    for kol in range(len(kart[rad])):
        x = kol * STR
        y = rad * STR
        farge = farger[kart[rad][kol]]
        lerret.create_rectangle(x, y, x + STR, y + STR, fill=farge, outline='')

vindu.mainloop()

# kart[rad][kol] er tallet i en rute. Tallet brukes som plass i lista farger.
# Dataene og tegningen er skilt fra hverandre. Vil du endre kartet,
# endrer du lista, ikke tegnekoden. Det er slik en simulering virker:
# lista endres, og så tegnes den på nytt.


# 9. Tilfeldighet

vindu = tk.Tk()
vindu.title('Seksjon 9: en tilfeldig skog')
lerret = tk.Canvas(vindu, width=40 * 10, height=40 * 10, bg='wheat')
lerret.pack()

for rad in range(40):
    for kol in range(40):
        if random.random() < 0.3:
            x = kol * 10
            y = rad * 10
            lerret.create_rectangle(x, y, x + 10, y + 10, fill='forestgreen', outline='')

vindu.mainloop()

# random.random() gir et tall mellom 0 og 1. Er det under 0.3, skjer det
# i 30 % av tilfellene. Kjør fila flere ganger, og skogen blir ny hver gang.
# Eksamen V2025 oppgave 9 starter akkurat slik: et rutenett der hver rute kan
# bli et tre med en gitt sannsynlighet. I uke 50 får skogen liv.
