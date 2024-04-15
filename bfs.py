from collections import deque
from constants import GSIZE_H, GSIZE_W, WIDTH, HEIGHT


class State: # zamiast nieczytelnej tupli jako uporzadkowanej trojki mamy klase jako aktualny stan
    def __init__(self, x, y, direction):
        self.x = x
        self.y = y
        self.direction = direction       
        
        
class Node:
    def __init__(self, x, y, direction, action, parent):
        self.x = x
        self.y = y
        self.direction = direction
        self.action = action # pole do koncowego odczytania
        self.parent = parent 
    def __eq__(self, other): # zmieniamy porownywanie z identyfikatorow na wartosci obiektow
        return self.x == other.x and self.y == other.y and self.direction == other.direction # porownanie stanow rowniez dla roznych instancji klas


class Obstacle_bfs:
    def __init__(self, x, y):
        self.x = x
        self.y = y



def move_forward(state):
    x, y = state.x, state.y
    if state.direction == 'north':
        y -= 50
    elif state.direction == 'south':
        y += 50
    elif state.direction == 'west':
        x -= 50
    elif state.direction == 'east':
        x += 50
    return x, y

def turn_left(state):
    directions = ['north', 'west', 'south', 'east']
    current_index = directions.index(state.direction)
    new_index = (current_index + 1) % 4
    return directions[new_index]

def turn_right(state):
    directions = ['north', 'west', 'south', 'east']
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

def can_move(state, obstacles):
    # czy nowy stan nie wychodzi poza plansze
    if not (0 <= state.x <= GSIZE_H*HEIGHT and 0 <= state.y <= GSIZE_W*WIDTH):
        return False

    # czy nowy stan nie wchodzi na przeszkode
    for obstacle in obstacles:
        if state.x == obstacle.x and state.y == obstacle.y:
            return False

    return True


def graph_search(fringe, explored, istate, obstacles):
    fringe.append(Node(istate.x, istate.y, istate.direction, None, None))

    while fringe:
        elem = fringe.popleft()

        if goal_test(elem.x, elem.y):
            return build_action_sequence(elem)

        explored.append(elem)

        for action, state in succ(State(elem.x, elem.y, elem.direction), obstacles):
            if state not in fringe and state not in explored: # dziala bo Node zawiera zmienione __eq__
                x = Node(state.x, state.y, state.direction, action, elem)
                fringe.append(x)

    return False


def goal_test(x, y):
    # przyklad hard coded
    return x == 400 and y == 550


fringe = deque()
explored = []
istate = State(150, 400, 'east') 
obstacles_bfs = [Obstacle_bfs(350, 500), Obstacle_bfs(400, 500), Obstacle_bfs(350, 550)]

actions = graph_search(fringe, explored, istate, obstacles_bfs)
#print(actions)




