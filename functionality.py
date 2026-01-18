import random
import time
from database import Map

maps = Map('map.txt') 
streets = maps.landmarks()

current_time = time.localtime()
current_hour = current_time.tm_hour

MORNING = 6
AFTERNOON = 12
EVENING = 18
NIGHT = 22

class Node():
    def __init__(self, position=None, parent=None):
        self.position = position
        self.parent = parent
        self.distance = 0
        self.heuristic = 0
        self.cost = 0

    def __eq__(self, other):
        return isinstance(other, tuple) and self.position == other.position
        
    def __lt__(self, other):
        return self.cost < other.cost
    
    def __hash__(self):
        return hash(self.position)

class Functionality():
    def __init__(self):
        self.map = maps.create_map()
        self.location = (1, 1)

    def find_lowest_cost(self, open_list):
        lowest_code_node = open_list[0]
        for node in open_list:
            if (node.cost < lowest_code_node.cost):
                lowest_code_node = node
        return lowest_code_node

    def heuristic(self, current, destination):
        return ((abs(current[0] - destination[0]))** 2 + (abs(current[1] - destination[1]))**2)**1/2

    def search(self, starting_point, destination):
        starting_node = Node(starting_point)
        destination_node = Node(destination)

        open_list = [starting_node]
        closed_list = set()

        while open_list:
            current_node = self.find_lowest_cost(open_list)
            open_list.remove(current_node)
            closed_list.add(current_node.position)

            if (current_node.position == destination_node.position):
                path = []
                while current_node:
                    path.append(current_node.position)
                    current_node = current_node.parent
                return path[::-1]

            neighbors = [(0, -1), (0, 1), (-1, 0), (1, 0)]
            for new_position in neighbors:
                node_position = (current_node.position[0] + new_position[0], current_node.position[1] + new_position[1])

                if ((0 <= node_position[0] < len(self.map)) and (0 <= node_position[1] < len(self.map[0])) and (self.map[node_position[0]][node_position[1]] != '#') and (self.map[node_position[0]][node_position[1]] is not None)):
                    new_node = Node(node_position, current_node)

                    if (new_node.position not in closed_list):
                        new_node.distance = current_node.distance + 1
                        new_node.heuristic = self.heuristic(new_node.position, destination_node.position)
                        new_node.cost = new_node.distance + new_node.heuristic

                        if (not any(open_node for open_node in open_list if new_node == open_node and new_node.distance > open_node.distance)):
                            open_list.append(new_node)
        
        return None
            
    def traffic(self):
        if (MORNING <= current_hour <= AFTERNOON):
            num_obsticles = random.randint(500, 1000)

            i = 0
            while (i < num_obsticles):
                x = random.randint(0, 101)
                y = random.randint(0, 68)
                if (self.map[x][y] == ' '):
                    self.map[x][y] = None

                i += 1
        elif (AFTERNOON <= current_hour <= EVENING):
            num_obsticles = random.randint(100, 500)

            i = 0
            while (i < num_obsticles):
                x = random.randint(0, 101)
                y = random.randint(0, 68)
                if (self.map[x][y] == ' '):
                    self.map[x][y] = None

                i += 1
        elif (EVENING <= current_hour <= NIGHT):
            num_obsticles = random.randint(10, 50)

            i = 0
            while (i < num_obsticles):
                x = random.randint(0, 101)
                y = random.randint(0, 68)
                if (self.map[x][y] == ' '):
                    self.map[x][y] = None

                i += 1
        else:
            num_obsticles = random.randint(0, 10)

            i = 0
            while (i < num_obsticles):
                x = random.randint(0, 101)
                y = random.randint(0, 68)
                if (self.map[x][y] == ' '):
                    self.map[x][y] = None

                i += 1        
        
        return self.map
    
    def get_location(self):
        return self.location

    def get_directions(self, starting_point, destination):
        path = self.search(starting_point, destination)
        self.location = path[-1]
        directions = []

        for i, direction in enumerate(path):
            if (i < len(path) - 1):
                x = path[i + 1][0] - direction[0]
                y = path[i + 1][1] - direction[1]
                if (x == -1):
                    directions.append("Left")
                elif (x == 1):
                    directions.append("Right")
                elif (y == -1):
                    directions.append("Down")
                elif (y == 1):
                    directions.append("Up")
        
        return directions