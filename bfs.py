from collections import deque

class Istate:
    def __init__(self, direction, x, y):
        self.direction = direction
        self.x = x
        self.y = y
        
        
class Node:
    def __init__(self, action, direction, parent, x, y):
        self.x = x
        self.y = y
        self.direction = direction
        self.action = action # pole do koncowego odczytania
        self.parent = parent 
    def __eq__(self, other): # zmieniamy porownywanie z identyfikatorow na wartosci obiektow
        return self.x == other.x and self.y == other.y and self.direction == other.direction # porownanie stanow rowniez dla roznych instancji klas
                               

def goal_test(x, y):
    # Przykładowy test celu
    return x == 400 and y == 550
        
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

def succ(state):
    return [('forward', Istate(state.direction, *move_forward(state))), # typ istate bo nie potrzebujemy
            ('left', Istate(turn_left(state), state.x, state.y)),
            ('right', Istate(turn_right(state), state.x, state.y))]


def build_action_sequence(node):
    actions = []
    while node.parent:
        actions.append(node.action)
        node = node.parent
    actions.reverse()
    return actions


def graph_search(fringe, explored, istate):
    fringe.append(Node(None, istate.direction, None, istate.x, istate.y))

    while fringe:
        elem = fringe.popleft()

        if goal_test(elem.x, elem.y):
            return build_action_sequence(elem)

        explored.append(elem)

        for action, state in succ(Istate(elem.direction, elem.x, elem.y)):
            if state not in fringe and state not in explored: # dziala bo Node zawiera zmienione __eq__
                x = Node(action, state.direction, elem, state.x, state.y)
                fringe.append(x)

    return False




fringe = deque()
explored = []
istate = Istate('east', 150, 400) # sprawdizc potem dla north


actions = graph_search(fringe, explored, istate)
print(actions)










