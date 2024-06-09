import numpy as np
import constants
from zones import Zones
from obstacles import Obstacle
from geneticalgorithm import geneticalgorithm as ga
import math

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
        wynPom = Bcord+Ccord+Tcord+Ocord+dd+d_cent
        wyn.append(wynPom)
        odw.append((x,y))
    #print("---", sum(wyn))
    return -sum(wyn)


varbound=np.array(([0,33], [0,16])*10)
#print(varbound)

algorithm_param = {'max_num_iteration': 1000,
                   'population_size':100,
                   'mutation_probability':0.1,
                   'elit_ratio': 0.01,
                   'crossover_probability': 0.5,
                   'parents_portion': 0.3,
                   'crossover_type':'uniform',
                   'max_iteration_without_improv':None}

model=ga(function=f,
            dimension=20,
            variable_type='int',
            variable_boundaries=varbound,
            algorithm_parameters=algorithm_param)
model.run()

X= [0,0,23,6,14,10]
var = model.best_variable
print(var)

