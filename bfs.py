from constants import GSIZE_H, GSIZE_W, BFS_GOAL_X, BFS_GOAL_Y


class State: 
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


def graph_search(fringe, explored, istate, obstacles,coordinates):
    fringe.append(Node(istate.x, istate.y, istate.direction, None, None))

    while fringe:
        elem = fringe.popleft()

        if (elem.x == coordinates[0] and elem.y == coordinates[1]):
            return build_action_sequence(elem)

        explored.append(elem)

        for action, state in succ(State(elem.x, elem.y, elem.direction), obstacles):
            if state not in fringe and state not in explored: # dziala bo Node zawiera zmienione __eq__
                x = Node(state.x, state.y, state.direction, action, elem)
                fringe.append(x)

    return False


def goal_test(x, y):
    return x == BFS_GOAL_X and y == BFS_GOAL_Y



