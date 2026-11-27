from First_Module import MatchCase

class World:
    def __init__(self, num, length_value, width_value):
        self.num = num
        self.length_value = length_value
        self.width_value = width_value

    def area_of_square(self, length):  
        print(f"Area of square is {length*length}")

    def perimeter_of_square(self, length):  
        print(f"Perimeter of square is {4*length}")

    def area_of_rectangle(self, length, width):  
        print(f"Area of Rectangle is {length*width}")

    def perimeter_of_rectangle(self, length, width):  
        print(f"Perimeter of Rectangle is {2*(length + width)}")

if __name__ == "__main__":
    num = int(input("Enter your selection::: "))
    if num == 1:
        input_length = int(input("Enter a value for length:::: "))
        input_width = input_length
    elif num == 2:
        input_length = int(input("Enter a value for length:::: "))
        input_width = int(input("Enter a value for width:::: "))
    elif num == 3:
            input_length = int(input("Enter a value for length:::: "))
            input_width = int(input("Enter a value for width:::: "))
    elif num == 4:
            input_length = int(input("Enter a value for length:::: "))
            input_width = int(input("Enter a value for width:::: "))
                
    
    obj1 = World(num, input_length, input_width)
    obj = MatchCase(obj1)
    obj.matchCaseDemo(num, input_length, input_width)