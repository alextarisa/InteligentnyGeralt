from collections import deque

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
    return [('forward', State(*move_forward(state), state.direction)), 
            ('left', State(state.x, state.y, turn_left(state))),
            ('right', State(state.x, state.y, turn_right(state)))]


def build_action_sequence(node):
    actions = []
    while node.parent:
        actions.append(node.action)
        node = node.parent
    actions.reverse()
    return actions


def graph_search(fringe, explored, istate):
    fringe.append(Node(istate.x, istate.y, istate.direction, None, None))

    while fringe:
        elem = fringe.popleft()

        if goal_test(elem.x, elem.y):
            return build_action_sequence(elem)

        explored.append(elem)

        for action, state in succ(State(elem.x, elem.y, elem.direction)):
            if state not in fringe and state not in explored: # dziala bo Node zawiera zmienione __eq__
                x = Node(state.x, state.y, state.direction, action, elem)
                fringe.append(x)

    return False


def goal_test(x, y): # to-do: sprawdzenie niepoprawnych wartosci
    # przyklad hard coded
    return x == 400 and y == 550


fringe = deque()
explored = []
istate = State(150, 400, 'east') 


actions = graph_search(fringe, explored, istate)
print(actions)










