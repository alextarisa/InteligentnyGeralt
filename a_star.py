from constants import GSIZE_H, GSIZE_W, BFS_GOAL_X, BFS_GOAL_Y, KOSZT_RZEKA, KOSZT_ZWYKLEPOLE, KOSZT_KRZAKI
import heapq
import halfObstacles
class State:
    def __init__(self, x, y, direction):
        self.x = x
        self.y = y
        self.direction = direction

        def __eq__(self, other):  # zmieniamy porownywanie z identyfikatorow na wartosci obiektow
            return self.x == other.x and self.y == other.y and self.direction == other.direction


class Node:
    def __init__(self, x, y, direction, action, parent, path_cost):
        self.x = x
        self.y = y
        self.direction = direction
        self.action = action  # pole do koncowego odczytania
        self.parent = parent
        self.path_cost = path_cost

    def __eq__(self, other):  # zmieniamy porownywanie z identyfikatorow na wartosci obiektow
        return self.x == other.x and self.y == other.y and self.direction == other.direction  # porownanie stanow rowniez dla roznych instancji klas

    def __lt__(self, other):
        return self.path_cost < other.path_cost


class Obstacle_bfs:
    def __init__(self, x, y):
        self.x = x
        self.y = y


def move_forward(state):
    x, y = state.x, state.y
    if state.direction == 'up':
        y -= 1
    elif state.direction == 'down':
        y += 1
    elif state.direction == 'left':
        x -= 1
    elif state.direction == 'right':
        x += 1
    return x, y


def turn_left(state):
    directions = ['up', 'left', 'down', 'right']
    current_index = directions.index(state.direction)
    new_index = (current_index + 1) % 4
    return directions[new_index]


def turn_right(state):
    directions = ['up', 'left', 'down', 'right']
    current_index = directions.index(state.direction)
    new_index = (current_index - 1)
    return directions[new_index]


def build_action_sequence(node):
    actions = []
    while node.parent:
        actions.append(node.action)
        node = node.parent
    actions.reverse()
    return actions


def succ(state, obstacles):
    next_states = []
    for action, next_state in [
        ('forward', State(*move_forward(state), state.direction)),
        ('left', State(state.x, state.y, turn_left(state))),
        ('right', State(state.x, state.y, turn_right(state)))
    ]:
        if can_move(next_state, obstacles):
            next_states.append((action, next_state))

    return next_states

def koszt_wejscia_na_pole(x, y):
    halfObstacles_river_coordinates = [
        (18,0),(18,1),(18,2),(16,3),(17,3),(18,3),(15,4),(16,4),(17,4),(15,5),(16,5),(14,6),(15,6),(14,7),(15,7),
        (14,8),(15,8),(15,9),(16,9),(17,9),(16,13),(17,13),(18,13),(15,14),(16,14),(17,14),(14,15),(15,15),(16,15),(14,16),(15,16),(16,16)
        ]
    halfObstacles_bush_coordinates = [
        (0,2),(1,2),(0,3),(1,3),(2,3),(0,4),(1,4),(2,4),(0,5),(1,5),(2,5),(2,8),(3,8),(2,9),(3,9),(12,0),(13,0),(1,16),(2,16),(3,16),(9,2),(6,3),(7,3),(8,3),(9,3),(6,4),(7,4),(8,4),(9,4),
        (8,10),(9,10),(10,10),(11,10),(8,11),(9,11),(10,11),(11,11),(8,12),(9,12),(10,12),(11,12),(8,13),(9,13),(10,13),(11,13),
        (23,1),(24,1),(23,2),(24,2),(23,3),(24,3),(24,3),(24,7),(32,1),(33,1),(31,2),(32,2),(33,2),(31,3),(32,3),(33,3),(32,4),(33,4),(29,10),
        (30,10),(31,10),(29,11),(30,11),(31,11),(29,12),(30,12),(29,13),(30,13),(29,14),(28,14),(27,14),(26,14),(25,14),(24,14),(23,14),(25,15),(24,15),(23,15)
        ]
    for pos in halfObstacles_river_coordinates:
        posX, posY = pos
        if x == posX and y == posY:
            return KOSZT_RZEKA
    for pos in halfObstacles_bush_coordinates:
        posX, posY = pos
        if x==posX and y == posY:
            return KOSZT_KRZAKI
    return KOSZT_ZWYKLEPOLE





def can_move(state, obstacles_positions):
    # czy nowy stan nie wychodzi poza plansze
    if not (0 <= state.x < GSIZE_W and 0 <= state.y < GSIZE_H):
        return False

    # czy nowy stan nie wchodzi na przeszkode
    for obstacle in obstacles_positions:
        obstacleX, obstacleY = obstacle
        if state.x == obstacleX and state.y == obstacleY:
            return False

    return True

def koszt_sciezki(parent, x, y):
    if parent.x == x and parent.y == y:
        return parent.path_cost #+ 1 #Koszt obrotu
    else:
        return parent.path_cost+koszt_wejscia_na_pole(x, y)

def graph_search(fringe, explored, istate, obstacles, goal_x, goal_y):
    #print("wszedł w A*")
    ile_podmian=[]
    node = Node(istate.x, istate.y, istate.direction, None, None, 0)
    heapq.heappush(fringe, (node.path_cost, node))
    while fringe:
        #print(heapq.heappop(fringe))
        z, elem = heapq.heappop(fringe)
        #print(z, elem)

        if goal_test(elem.x, elem.y,goal_x,goal_y):
            #print(len(ile_podmian), "Koszt: ", elem.path_cost)

            return build_action_sequence(elem)

        explored.append(elem)
        #print(explored)

        for action, state in succ(State(elem.x, elem.y, elem.direction), obstacles):

            x = Node(state.x, state.y, state.direction, action, elem, koszt_sciezki(elem, state.x, state.y))
            p = x.path_cost+(abs(state.x - goal_x)+abs(state.y - goal_y))
            #print(p, state.x, state.y, state.direction)


            if (state not in i for i in fringe) and state not in explored:  # dziala bo Node zawiera zmienione __eq__
                heapq.heappush(fringe, (p, x))
                #print('if warunek)')
            else:

                for i in fringe:
                    priority, ix = i
                    if ix.x == state.x and ix.y == state.y: #ix == state: #

                        if priority>p:
                            fringe.remove((priority,ix))
                            heapq.heappush(fringe, (p, x))
                            ile_podmian.append(1)
                            #print(priority, p, " podmiana")



    return False
##def Piorytet2(h, el):
##    for i in h:
##        x, y = i
##        if y == el:
##            return x
##    return False
##
def goal_test(x, y, goal_x, goal_y):
    return x == goal_x and y == goal_y

#h = PriorityQueue()
#h.put((1, 'a'))
#h.put((2, 'b'))
#h.put((3, 'c'))
#h.put((4, 'd'))
#h.put((5, 'e'))
#
#def Piorytet(h, el):
#    hcopy = PriorityQueue(copy.deepcopy(h))
#    while hcopy:
#        x,y = hcopy.get()
#        if y==el:
#            return x
#    return False
#q = []
#
#
#print(q)
#for x,y in q:
#    print(y)
#
#print(Piorytet2(q, 'b'))
#
#
#node = Node(0, 2, None, None, None, 0)
#node2 = Node(1, 0, None, None, None, koszt_sciezki(0,1))
#print(node.path_cost)
#
#heapq.heappush(q, (node.path_cost, node))
#heapq.heappush(q, (node2.path_cost, node2))
#print(q)
