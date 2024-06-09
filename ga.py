import numpy as np
import constants
from zones import Zones
import math
from numpy.random import randint
from numpy.random import rand
import random


def f(X):
    wyn=[]
    odw=[]

    for i in range(0, len(X), 2):
        d_cent = 0
        x = X[i]
        y = X[i + 1]
        dd = 0
        #print(x, y)
        if (x,y) in odw:
            Ocord = -1000
        elif (x,y) == (0,2):
            Ocord = -1000
        else:
            Ocord = 0
        if (x, y) in constants.OBSTACELS:
            Bcord = -1000
        else:
            Bcord = 0
        if (x, y) in constants.HALF_OBSTACELS_RIVER:
            Ccord = -100
        else:
            Ccord =  0
        if (x, y) not in constants.HALF_OBSTACELS_BUSHES:
            Tcord = -100
        else:
            Tcord = 0
        for (xo, yo) in odw:
            dd = dd+math.sqrt((x-xo)*(x-xo)+(y-yo)*(y-yo))
            #print(dd)

        d_cent = d_cent+ math.sqrt((0 - x)*(0 - x) + (2 - y)*(2 - y))
        wynPom = Bcord+Ccord+Tcord+Ocord+dd
        wyn.append(wynPom)
        odw.append((x,y))
    #print("---", sum(wyn))
    return -sum(wyn)


def invidual(varbound):
        invid = [np.random.randint(el[0], el[1]) for el in varbound]
        return invid
def population(size, varbound):
    population = [invidual(varbound) for _ in range(size)]
    return population

def selection(population, scores, k=3):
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
                invidual[i] = random.randint(0,17)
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
                #print(">%d, new best f(%s) = %f" % (gen, pop[i], scores[i]))

        selected = [selection(pop, scores) for _ in range(n_pop)]

        children = list()
        for i in range(0, n_pop, 2):
            p1, p2 = selected[i], selected[i+1]
            for c in crossover(p1, p2, r_cross):
                mutation(c, r_mut)
                children.append(c)
        pop = children
    return [best, best_eval]



varbound=np.array(([0,33], [0,16])*10)
n_iter = 800
n_pop = 100
r_cros = 0.9
r_mut = 0.1
best, score = genetic_algorith(f, varbound, n_iter, n_pop, r_cros, r_mut)
#print(best)

def best_to_coords(best):
    wyn = []
    for i in range(0, len(best), 2):
        x, y = best[i], best[i+1]
        wyn.append((x,y))
    return wyn

GA_COORDS = best_to_coords(best)
print(GA_COORDS)

