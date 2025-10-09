from turtle import *
# Denis Dreano, 1M4

# Configure la tortue
d = 40 # longueur de base
width(3) # Largeur de trait

#------- Fonctions de lettre ---------

def O():
    dot() # marque le départ du tracé
 # marque le départ du tracé
    
    fillcolor('yellow')
    begin_fill()
    
    # dessine un carré de côté 2d
    forward(2 * d)
    left(90)
    forward(2 * d)
    left(90)
    forward(2 * d)
    left(90)
    forward(2 * d)
    left(90)
    
    end_fill()

def I():
    dot() # marque le départ du tracé
    
    fillcolor('cyan')
    begin_fill()
    
    # dessine un rectangle de largeur d et de longueur 4d
    forward(4 * d)
    left(90)
    forward(d)
    left(90)
    forward(4 * d)
    left(90)
    forward(d)
    
    end_fill()
    
def T():
    dot() # marque le départ du tracé
    
    fillcolor('magenta')
    begin_fill()
    
    # Dessine un T
    forward(3 * d)
    left(90)
    forward(d)
    right(-90)
    forward(d)
    left(-90)
    forward(d)
    right(-90)
    forward(d)
    right(-90)
    forward(d)
    left(-90)
    forward(d)
    left(90)
    forward(d)
    
    end_fill()
    
def L():
    dot() # marque le départ du tracé
    
    fillcolor('orange')
    begin_fill()
    
    forward(2 * d)
    left(90)
    forward(d)
    right(-90)
    forward(d)
    right(90)
    forward(2 * d)
    left(90)
    forward(d)
    left(90)
    forward(3 * d)
    
    end_fill()
    
def J():
    dot() # marque le départ du tracé
    
    fillcolor('blue')
    begin_fill()
    
    # dessine le J
    forward(2 * d)
    left(90)
    forward(3 * d)
    left(90)
    forward(d)
    left(90)
    forward(2 * d)
    right(90)
    forward(d)
    left(90)
    forward(d)
    
    end_fill()
    
def Z():
    dot() # marque le départ du tracé
    
    fillcolor('red')
    begin_fill()
    
    # Dessine le Z
    forward(2 * d)
    left(90)
    forward(d)
    left(90)
    forward(d)
    right(90)
    forward(d)
    left(90)
    forward(2 * d)
    left(90)
    forward(d)
    left(90)
    forward(d)
    right(90)
    forward(d)
    
    end_fill()
    
def S():
    dot() # marque le départ du tracé
    
    fillcolor('lime')
    begin_fill()
    
    # dessine le S
    forward(2 * d)
    left(90)
    forward(d)
    right(90)
    forward(d)
    left(90)
    forward(d)
    left(90)
    forward(2 * d)
    left(90)
    forward(d)
    right(90)
    forward(d)
    left(90)
    forward(d)
    
    end_fill()

# va à la position de départ
back(200)

# dessine le O en bas à gauche
O()

# dessine le S en bas à gauche
forward(2 * d)
S()

# dessine le T du bas
right(-90)
forward(2 * d)
T()

# dessine le J en bas à droite
left(90)
forward(3 * d)
J()

# dessine le I vertical tout à droite
left(90)
forward(3 * d)
left(90)
I()

# dessine le I allongé
left(90)
forward(4 * d)
left(90)
forward(d)
I()

# Dessine le O de droite
backward(d)
left(90)
forward(d)
O()

# dessine le Z en haut
forward(3 * d)
right(90)
forward(d)
left(90)
Z()

# dessine le L en haut à droite
left(90)
forward(5*d)
left(90)
L()

# dessine le T de gauche
up()
left(90)
forward(d)
left(90)
forward(4 * d)
down()
left(180)

# forward(d)
# right(90)
# forward(3 * d)
# setheading(180)
T()
# hideturtle()
# done()
