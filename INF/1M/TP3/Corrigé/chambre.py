from turtle import *
# Dreano Denis , 1M4

def chaise():
    down() # commence le tracé
    
    # dessine la chaise
    left(90)
    forward(100)
    back(50)
    right(90)
    forward(50)
    right(90)
    forward(50)
    left(90)
    
    up() # finit le tracé

def lit():
    down()
    
    # dessine le lit
    left(90)
    forward(100)
    backward(60)
    right(90)
    forward(190)
    right(90)
    forward(40)
    backward(40)
    right(90)
    forward(150)
    right(90)
    forward(30)
    left(90)
    forward(40)
    
    up()
    

# dessine une chaise verte
pencolor('forestgreen')
chaise()

# dessine une chaise bleue
forward(20)
pencolor('blue')
chaise()

# dessine un lit cyan
forward(20)
pencolor('aqua')
lit()

done()