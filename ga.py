import numpy as np
import constants

import math
from numpy.random import randint
from numpy.random import rand
import random



def f(X):
    wyn=[]
    odwl=[]
    odwm=[]
    odww=[]
    odwg = []
    ludzie=X[:6]
    misie = X[6:12]
    wilki = X[12:22]
    gryfy = X[22:]

    #ludzie
    for i in range(0, len(ludzie), 2):
        d_cent = 0
        x = ludzie[i]
        y = ludzie[i + 1]
        dd = []

        #kara za przeszkody - ludzie
        if (x,y) in constants.OBSTACELS:
            Ocord = -1000
        else:
            Ocord = 0

        #kara za zajete miejsce
        if (x, y) in odwl:
            Tcord = -1000
        elif (x, y) == (0, 2):
            Tcord = -1000
        else:
            Tcord = 0

        #kara za punkt startowy
        if (x, y) in constants.START_ZONE:
            Bcord = -1000
        else:
            Bcord = 0

        # Jak poza safe zone - kara
        if (x, y) not in constants.SAFE_ZONE:
            Ccord = -500
        else:
            Ccord =  0

        #nagroda za odległość od siebie
        if i>0:
            for (xo, yo) in odwl:

                dd.append(math.sqrt((x-xo)*(x-xo)+(y-yo)*(y-yo)))
            #print(dd)
        if i==0:
            wynPom = Bcord + Tcord + Ccord + Ocord
        else:
            wynPom = Bcord + Tcord + Ccord + Ocord + min(dd)*8

        wyn.append(wynPom)
        odwl.append((x,y))
    #wilki
    for i in range(0, len(wilki), 2):
        d_cent = 0
        x = wilki[i]
        y = wilki[i + 1]
        dd = 0

        # kara za przeszkody - misie
        if (x, y) in constants.OBSTACELS:
            Ocord = -1000
        elif (x, y) == (0, 2):
            Ocord = -1000
        else:
            Ocord = 0

        #kara za zajete miejsce
        if (x, y) in odwl+odww:
            Tcord = -1000
        elif (x, y) == (0, 2):
            Tcord = -1000
        else:
            Tcord = 0

        # kara za punkt startowy
        if (x, y) in constants.START_ZONE:
            Bcord = -1000
        else:
            Bcord = 0

        # Jak poza bestie zone - kara
        if (x, y) in constants.GRYF_ZONE:
            Ccord = -10
        elif (x,y) not in constants.BESTIE_ZONE:
            Ccord = -100
        else:
            Ccord = 0

        # kara za odległość od siebie
        for (xo, yo) in odww:
            dd = dd + math.sqrt((x - xo) * (x - xo) + (y - yo) * (y - yo))
            # print(dd)

        wynPom = Bcord + Tcord+  Ccord + Ocord - dd
        wyn.append(wynPom)
        odww.append((x, y))
    #misie

    for i in range(0, len(misie), 2):
        d_cent = 0
        x = misie[i]
        y = misie[i + 1]
        dd = 0

        # kara za przeszkody - misie
        if (x, y) in constants.OBSTACELS:
            Ocord = -1000
        elif (x, y) == (0, 2):
            Ocord = -1000
        else:
            Ocord = 0

        #kara za zajete miejsce
        if (x, y) in odwl+odww+odwm:
            Tcord = -1000
        elif (x, y) == (0, 2):
            Tcord = -1000
        else:
            Tcord = 0

        # kara za punkt startowy
        if (x, y) in constants.START_ZONE:
            Bcord = -1000
        else:
            Bcord = 0

        # Jak poza bestie zone - kara
        if (x, y) in constants.GRYF_ZONE:
            Ccord = -10
        elif (x,y) not in constants.BESTIE_ZONE:
            Ccord = -100
        else:
            Ccord = 0

        # nagroda za odległość od siebie

        for (xo, yo) in odwl+odwm+odww:
             dd = dd + math.sqrt((x - xo) * (x - xo) + (y - yo) * (y - yo))
            # print(dd)

        wynPom = Bcord + Ccord +Tcord + Ocord + dd
        wyn.append(wynPom)
        odwm.append((x, y))



    #gryfy
    for i in range(0, len(gryfy), 2):
        d_cent = 0
        x = gryfy[i]
        y = gryfy[i + 1]
        dd = 0

        # kara za przeszkody - misie
        if (x, y) in constants.OBSTACELS:
            Ocord = -1000
        elif (x, y) == (0, 2):
            Ocord = -1000
        else:
            Ocord = 0

        #kara za zajete miejsce
        if (x, y) in odwl+odww+odww+odwg:
            Tcord = -1000
        elif (x, y) == (0, 2):
            Tcord = -1000
        else:
            Tcord = 0

        # kara za punkt startowy
        if (x, y) in constants.START_ZONE:
            Bcord = -1000
        else:
            Bcord = 0

        # Jak poza bestie zone - kara
        if (x, y) in constants.GRYF_ZONE:
            Ccord = 0
        elif (x,y) not in constants.BESTIE_ZONE:
            Ccord = -10
        else:
            Ccord = -100

        # nagroda za odległość od siebie
        for (xo, yo) in odwl+ odwg+odwm+odww:
            dd = dd + math.sqrt((x - xo) * (x - xo) + (y - yo) * (y - yo))
            # print(dd)

        wynPom = Bcord + Ccord +Tcord+ Ocord + dd
        wyn.append(wynPom)
        odwg.append((x, y))


    #print("---", sum(wyn))
    return -sum(wyn)


def invidual(varbound):
        invid = [np.random.randint(el[0], el[1]) for el in varbound]
        return invid
def population(size, varbound):
    population = [invidual(varbound) for _ in range(size)]
    return population

def selection_ruletka(population, scores):
    total_scores = sum(scores)
    relative_fitnes = [f/total_scores for f in scores]
    cum_propability = [sum(relative_fitnes[:i+1]) for i in range(len(relative_fitnes))]
    rand = random.random
    for i, cp in enumerate(cum_propability):
        if rand() <= cp:
            return population[i]


def selection(population, scores, k=5):
    selection_ix = randint(len(population))
    for ix in randint(0, len(population), k-1):
        if scores[ix] < scores[selection_ix]:
            selection_ix=ix
    return population[selection_ix]

def crossover(p1, p2, r_cross):
    c1, c2 = p1.copy(), p2.copy()
    if rand() < r_cross:
        pt = randint(1, len(p1)-2)
        c1 = p1[:pt]+p2[pt:]
        c2 = p2[:pt]+p1[pt:]
    return [c1, c2]

def mutation(invidual, r_mut):
    rand1 = random.random
    #print(rand1)
    for i in range(len(invidual)):
        r = rand()
        #print(r)
        if r < r_mut:

            if(i%2==0):
                invidual[i] = random.randint(0,33)
            else:
                invidual[i] = random.randint(0,16)
    return invidual

def genetic_algorith(fitness, bounds, n_iter, n_pop, r_cross, r_mut):
    pop = population(n_pop, bounds)

    best, best_eval = 0, fitness(pop[0])

    for gen in range(n_iter):
        scores = [fitness(el) for el in pop]
        for i in range(n_pop):
            if scores[i] < best_eval:
                best, best_eval = pop[i], scores[i]
                # Print function
                print(">%d, new best f(%s) = %f" % (gen, pop[i], scores[i]))

        selected = [selection_ruletka(pop, scores) for _ in range(n_pop)]

        children = list()
        for i in range(0, n_pop, 2):
            p1, p2 = selected[i], selected[i+1]
            for c in crossover(p1, p2, r_cross):
                mutation(c, r_mut)
                children.append(c)
        pop = children
    return [best, best_eval]



varbound=np.array(([0,33], [0,16])*12)
n_iter = 1500
n_pop = 100
r_cros = 0.9
r_mut = 0.15
best, score = genetic_algorith(f, varbound, n_iter, n_pop, r_cros, r_mut)
print(best)

def best_to_coords(best):
    wyn = []
    for i in range(0, len(best), 2):
        x, y = best[i], best[i+1]
        wyn.append((x,y))
    return wyn

GA_COORDS = best_to_coords(best)
print(GA_COORDS)
