class MatchCase:
    def __init__(self, world_instance):
        self.world = world_instance

    def matchCaseDemo(self, choice, length, width):
        match choice:
            case 1: 
                self.world.area_of_square(length)
            case 2: 
                self.world.perimeter_of_square(length)
            case 3: 
                self.world.area_of_rectangle(length, width)
            case 4: 
                self.world.perimeter_of_rectangle(length, width)