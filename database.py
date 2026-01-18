class Map():
    def __init__(self, file_name: str):
        self.file = file_name
        self.city_map = []
        self.street_position = []
        self.streets_name = {}
    
    def create_map(self):
        with open(self.file, "r") as f:
            for i, line in enumerate(f):
                row = []
                for j, column in enumerate(line.strip()):
                    if (column == '#'):
                        row.append('#')
                    else:
                        row.append(' ')
                        self.street_position.append((i, j))
                self.city_map.append(row)
        return self.city_map

    def landmarks(self):
        landmarks = {'First Street & Seventh Street': (1, 1), 
                        'First Street & Eighth Street': (1, 14),
                        'First Street & Ninth Street': (1, 28),
                        'First Street & Tenth Street': (1, 43),
                        'First Street & Eleventh Street': (1, 57),
                        'First Street & Twelfth Street': (1, 71),
                        'First Street & Thirteenth Street': (1, 86),
                        'First Street & Fourteenth Street': (1, 100),
                        'Second Street & Seventh Street': (14, 1), 
                        'Second Street & Eigth Street': (14, 14),   
                        'Second Street & Ninth Street': (14, 28),
                        'Second Street & Tenth Street': (14, 43),
                        'Second Street & Eleventh Street': (14, 57),
                        'Second Street & Twelfth Street': (14, 71),
                        'Second Street & Thirteenth Street': (14, 86),
                        'Second Street & Fourteenth Street': (14, 100),
                        'Third Street & Eight Street': (27, 14),
                        'Third Street & Ninth Street': (27, 28),
                        'Third Street & Tenth Street': (27, 43),
                        'Third Street & Eleventh Street': (27, 57),
                        'Third Street & Twelfth Street': (27, 71),
                        'Third Street & Thirteenth Street': (27, 86),
                        'Third Street & Fourteenth Street': (27, 100),
                        'Fourth Street & Ninth Stret': (40, 28), 
                        'Fourth Street & Tenth Street': (40, 43),
                        'Fourth Street & Eleventh Street': (40, 57),
                        'Fourth Street & Twelfth Street': (40, 71),
                        'Fourth Street & Thirteenth Street': (40, 86),
                        'Fourth Street & Fourteenth Street': (40, 100),
                        'Fifth Street & Ninth Street': (53, 28), 
                        'Fifth Street & Tenth Street': (53, 43),
                        'Fifth Street & Eleventh Street': (53, 57),
                        'Fifth Street & Twelfth Street': (53, 71),
                        'Fifth Street & Thirteenth Street': (53, 86),
                        'Fifth Street & Fourteenth Street': (53, 100),
                        'Sixth Street & Ninth Street': (66, 28),
                        'Sixth Street & Tenth Street': (66, 43),
                        'Sixth Street & Eleventh Street': (66, 57),
                        'Sixth Street & Twelfth Street': (66, 71),
                        'Sixth Street & Thirteenth Street': (66, 86),
                        'Sixth Street & Fourteenth Street': (66, 100),}
        
        return landmarks