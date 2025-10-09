---
title: TP 4
subtitle: Boucle `for` et `circle()`
author: Denis Dreano
---

Accueil
================================================================================

Plan de la scéance :

* Correction du TP 3
* Exercices du TP 4
* Ce qui est à rendre et qui sera évalué

Correction du TP 3
================================================================================

Donner un corrigé: 

* Exemples minimaux
* Bien nommé : 1 pt

* Programme chambre
    - minimum vital : respect des consignes
    - définition des fonctions : OK, Rappel
    - Commentaires (1/2 point pour ceux qui ont mis au moins leurs nom prenom sur les DEUX py)
    - Capture d'écran OK
    - Style: generalement OK pour les bloc, revoir pour les expressions
    - Up/Down

* Programme tetris
    - Consigne assez claire
    - Attention à envoyer les bons fichiers
    - Mettre les fonctions en haut
    - Tester les fonctions
    - `setheader()`?

TP 4
================================================================================

Chapitre 4 de Modulo : boucle `for` [:link:](https://apprendre.modulo-info.ch/prog1/repeter.html)
--------------------------------------------------------------------------------

### 4.1 Dessin d'un carré (important)

#### Box 1

Exemple du carré : on répète le même motif 4 fois

* Avancer
* Tourner

Comment dire à la tortue :

> avance et tourne 4 fois

Il y a moyen : **la boucle `for`**

#### Box 2

On replace le motif sous la boucle for

> [!IMPORTANT]
> Syntaxe de la boucle for :
>
> * `for` on dit qu'il y a une boucle
> * `i in range(4)` on répète 4 fois
> * **`:`** ce qui suit et qui est indenté est le motif qui est répété
> * ```
>    ____forward(d)
>    ____left(90)
>    ```
>    Le code qui est répéter
>    
> * on dit boucle car le programme revient sur lui-même.

Faire l'exercice 1: transformer en triangle

![solution exo 1](./img/Chap4_exo1.png)

```
from turtle import *
d = 100

for i in range(3):
    forward(d)
    left(120)
```

### 4.2 Variable d'itération `i` (important)

> [!IMPORTANT]
> que veut dire `i in range(4)`
> **Variable d'itération**
> on a vu qu`on a 4 itérations 
> à la première itération `i=0`, etc.

#### Box 1

* Voir `i`
* Changer les valeurs de `n`


### Polygone régulier (important)

> [!IMPORTANT]
> Combiner fonction et boucle
> 
> On enrichit le code pour le carré 
> 
> * bloc de la fonction
> * bloc de la boucle `for`
> * Qu'est ce qui se passe quand on appel la fonction


#### Exercice 2

Solution:

![solution de l'exercice 2](./img/Chap4_exo2.png)


```
from turtle import *

def triangle():
    for i in range(3):      # indentation 1 (bloc pour def)
        forward(100)        # indentation 2 (bloc pour for)
        left(120)

def carre():
    for i in range(4):
        forward(100)
        left(90)

def pentagone():
    for i in range(5):
        forward(100)
        left(72)
        
def hexagone():
    for i in range(6):
        forward(100)
        left(60)

triangle()
carre()
pentagone()
hexagone()
```


### 4.4 Escalier (non-essentiel)

#### Box 1

Montrer avec une itération

#### Exercice 3

![solution usine](img/Chap4_exo3.png)

solution :

```
from turtle import *

for i in range(4):
    left(45)
    forward(71)
    write(i)
    right(135)
    forward(50)
    left(90)

forward(80)
right(90)
forward(100)
right(90)
forward(4*50 + 80)
right(90)
forward(100)
```


### 4.5 Éventail (Optionnel)

Solution :

![Solution exo 4](img/Chap4_exo4.png)

```

from turtle import *
d = 100

for i in range(18):
    forward(d)
    write(i)
    backward(d)
    left(10 * 2)
```

### 4.8 Paquebot (Optionnel, fait extraire une longue fonction)

#### Exercice 8


Solution :

![Solution exo 8](img/Chap4_exo8.png)

```

from turtle import *

def paquebot():
    down()
    forward(200)
    left(80)
    forward(60)
    left(100)
    forward(220)
    left(100)
    forward(60)

    up()
    left(125)
    forward(40)
    right(45)

    for i in range(6):
        dot(20, 'lightgray')
        write(i)  
        forward(30)
        
paquebot()
backward(400)
right(90)
forward(100)
left(90)
paquebot()
```

### 4.11 Erreurs (Important, à faire devant les élèves)

> [!CAUTION]
> Il faut bien lire les erreurs pour bien comprendre d'où
> vient le problème. Ça fera travailler aussi votre anglais.

#### Exercice 11 : `ImportError`

Corrigé :

```
from turtle import *

for i in range(3):
    forward(100)
    left(120)
```

#### Exercice 12 : `SyntaxError`

```
from turtle import *

for i in range(3):
    forward(100)
    left(120)
```

#### Exercice 13 : `NameError`

```
from turtle import *

for i in range(3):
    forward(100)
    left(120)
```

#### Exercice 14 : `TypeError`

```
from turtle import *

for i in range(3):
    forward(100)
    left(120)
```


Chapitre 5 de Modulo : fonction `cercle()` [:link:](https://apprendre.modulo-info.ch/prog1/cercler.html)
--------------------------------------------------------------------------------

### 5.1 Fonction `circle()` (important : définit la fonction)

### 5.2 Fleur (pas essentiel)

### 5.3 Arc de cercle (important)

> [!IMPORTANT]
> Illustrer au tableau comment ça marche
> * `cercle(1, 360)
> * `cercle(2, 180)
> * `cercle(3, 90)

### 5.4 Carré arrondi (bonne illustration du précédent)



Devoirs à rendre
================================================================================

Faire les étapes avec les élèves

* Télécharger tp4_classe_nom_prenom.py
* renommer classe, nom et prénom.
* Ouvrir automatiquement les fichier .py avec Thonny

![ouvrir avec](img/ouvrir_avec.png)

* Ouvrir le fichier
* changer le commentaire nom etc


