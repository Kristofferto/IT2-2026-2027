# IT2 4B - bevegelse med after, økt 1
# Hver seksjon åpner sitt eget vindu. Lukk vinduet, så kommer neste seksjon.

import random
import tkinter as tk

BREDDE = 400
HOYDE = 300


# 1. Problemet

# Vi vil at en ball skal flytte seg. Det første mange prøver, er dette:
#
#   while True:
#       x += 3
#       lerret.create_oval(x, 100, x + 30, 130)
#       time.sleep(0.02)
#   vindu.mainloop()
#
# Vinduet viser aldri noe, og programmet henger. Løkka går for alltid,
# så Python kommer aldri til mainloop(), og det er mainloop() som tegner.
# Vi må be tkinter om å kjøre koden vår litt etter litt, og tegne i mellom.


# 2. after: kjør noe om litt

vindu = tk.Tk()
vindu.title('Seksjon 2: after')
lerret = tk.Canvas(vindu, width=BREDDE, height=HOYDE, bg='white')
lerret.pack()

sekunder = 0


def tell():
    global sekunder
    lerret.delete('all')
    lerret.create_text(BREDDE / 2, HOYDE / 2, text=str(sekunder), font=('Arial', 60))
    sekunder += 1
    vindu.after(1000, tell)  # kjør tell igjen om 1000 millisekunder


tell()
vindu.mainloop()

# after(1000, tell) sier: kjør tell om ett sekund. Uten parentes etter tell.
# Med parentes kjører tell med en gang, og kaller seg selv for alltid.
# Mellom hver gang får mainloop() tid til å tegne og passe på vinduet.


# 3. En ball som flytter seg

vindu = tk.Tk()
vindu.title('Seksjon 3: en ball')
lerret = tk.Canvas(vindu, width=BREDDE, height=HOYDE, bg='white')
lerret.pack()

x = 0


def oppdater():
    global x
    x += 3
    lerret.delete('all')  # visk ut alt
    lerret.create_oval(x, 135, x + 30, 165, fill='red')  # tegn på nytt
    vindu.after(20, oppdater)  # 50 ganger i sekundet


oppdater()
vindu.mainloop()

# En animasjon er mange bilder etter hverandre: flytt, visk ut, tegn.
# Kommenter bort lerret.delete('all'), så ser du hvorfor den trengs.
# Ballen forsvinner ut til høyre, fordi ingenting stopper den.


# 4. Sprett mot veggen

vindu = tk.Tk()
vindu.title('Seksjon 4: sprett')
lerret = tk.Canvas(vindu, width=BREDDE, height=HOYDE, bg='white')
lerret.pack()

x = 50
fart = 4


def oppdater():
    global x, fart
    x += fart
    if x < 0 or x + 30 > BREDDE:
        fart = -fart  # snu
    lerret.delete('all')
    lerret.create_oval(x, 135, x + 30, 165, fill='red')
    vindu.after(20, oppdater)


oppdater()
vindu.mainloop()

# Farten har fortegn: pluss er mot høyre, minus mot venstre.
# Når ballen treffer en vegg, snur vi fortegnet.
# Med to globale variabler blir det rotete. Med ti baller blir det umulig.


# 5. Ballen som objekt


class Ball:
    """En ball med posisjon og fart, som kan flytte og tegne seg selv."""

    def __init__(self, x, y, fart_x, fart_y, farge='red'):
        self.x = x
        self.y = y
        self.fart_x = fart_x
        self.fart_y = fart_y
        self.farge = farge
        self.r = 15

    def flytt(self):
        self.x += self.fart_x
        self.y += self.fart_y
        if self.x - self.r < 0 or self.x + self.r > BREDDE:
            self.fart_x = -self.fart_x
        if self.y - self.r < 0 or self.y + self.r > HOYDE:
            self.fart_y = -self.fart_y

    def tegn(self, lerret):
        r = self.r
        lerret.create_oval(self.x - r, self.y - r, self.x + r, self.y + r, fill=self.farge)


vindu = tk.Tk()
vindu.title('Seksjon 5: ballen som objekt')
lerret = tk.Canvas(vindu, width=BREDDE, height=HOYDE, bg='white')
lerret.pack()

ball = Ball(100, 100, 4, 3)


def oppdater():
    ball.flytt()
    lerret.delete('all')
    ball.tegn(lerret)
    vindu.after(20, oppdater)


oppdater()
vindu.mainloop()

# global er borte. Ballen husker sin egen posisjon og fart.
# oppdater sier bare hva som skal skje: flytt, visk ut, tegn.
# Hvordan ballen flytter og tegner seg, står i klassen. Det er abstraksjon.


# 6. Mange baller

vindu = tk.Tk()
vindu.title('Seksjon 6: mange baller')
lerret = tk.Canvas(vindu, width=BREDDE, height=HOYDE, bg='white')
lerret.pack()

baller = []
for i in range(15):
    x = random.randint(20, BREDDE - 20)
    y = random.randint(20, HOYDE - 20)
    farge = random.choice(['red', 'gold', 'royalblue', 'seagreen'])
    baller.append(Ball(x, y, random.choice([-4, -2, 2, 4]), random.choice([-3, 3]), farge))


def oppdater():
    lerret.delete('all')
    for ball in baller:
        ball.flytt()
        ball.tegn(lerret)
    vindu.after(20, oppdater)


oppdater()
vindu.mainloop()

# Én ball eller femten: oppdater er nesten lik. Lista gjør jobben.


# 7. To typer som oppfører seg likt


class Firkant(Ball):
    """En firkant som spretter som en ball, men tegnes som en firkant."""

    def tegn(self, lerret):
        r = self.r
        lerret.create_rectangle(self.x - r, self.y - r, self.x + r, self.y + r, fill='black')


vindu = tk.Tk()
vindu.title('Seksjon 7: polymorfisme')
lerret = tk.Canvas(vindu, width=BREDDE, height=HOYDE, bg='white')
lerret.pack()

ting = [Ball(60, 60, 3, 2), Firkant(200, 150, -2, 3), Ball(300, 80, -3, -3, 'gold')]


def oppdater():
    lerret.delete('all')
    for t in ting:
        t.flytt()
        t.tegn(lerret)
    vindu.after(20, oppdater)


oppdater()
vindu.mainloop()

# Firkant arver flytt fra Ball, og overstyrer tegn.
# Løkka kaller t.tegn(lerret) uten å vite hva t er. Det er polymorfisme.
#
#   FUNCTION oppdater()
#       visk ut lerretet
#       FOR hver t i ting
#           CALL t.flytt()
#           CALL t.tegn(lerret)
#       ENDFOR
#       CALL oppdater() igjen om 20 ms
#   ENDFUNCTION


# 8. Å stoppe

vindu = tk.Tk()
vindu.title('Seksjon 8: stopp')
lerret = tk.Canvas(vindu, width=BREDDE, height=HOYDE, bg='white')
lerret.pack()

ball = Ball(50, 150, 5, 0)
steg = 0


def oppdater():
    global steg
    steg += 1
    ball.flytt()
    lerret.delete('all')
    ball.tegn(lerret)
    if steg < 150:
        vindu.after(20, oppdater)
    else:
        lerret.create_text(BREDDE / 2, 40, text='Ferdig', font=('Arial', 24))


oppdater()
vindu.mainloop()

# Kaller vi ikke after igjen, stopper animasjonen. Vinduet står fortsatt.
# En simulering kan stoppe slik når et bunndyr dør, eller når brannen er slukket.
