

#The program creates cars, prints their details, lets the user change the colour of the first car,
#  then creates a second car and prints its colour.


# Create a class called Car. A class is a template for making car objects.
class Car:

    # This function/method runs automatically when a new Car object is created. 
    def __init__(self, colour, brand, fuel_type):  # __init__ called the constructor method,
                                                   # runs automatically when you create a new object from a class

        # Store the colour of the car in the object.
        self.colour = colour

        # Store the brand of the car in the object.
        self.brand = brand

        # Store the fuel type of the car in the object.
        self.fuel_type = fuel_type

    # Create a function/method that allows the user to change the car's colour.
    def change_colour(self): # Create a function/method called change_colour.

        # Ask the user to enter a new colour and store it in a variable.
        new_colour = input("Enter the new colour of the car:")

        # Replace the old colour with the new colour entered by the user.
        self.colour = new_colour


# Create the first car object with colour red, brand VW, and fuel type electric.
car1 = Car("red", "VW", "electric") # When this line runs, Python automatically calls the __init__ method.

# Print the colour of car1.
print(car1.colour)

# Print the fuel type of car1.
print(car1.fuel_type)

# Print the brand of car1.
print(car1.brand)

# Call the change_colour method to change the colour of car1.
car1.change_colour()

# Print the new colour of car1 after it has been changed.
print(car1.colour)

# Create the second car object with colour green, brand BMW, and fuel type petrol.
car2 = Car("green", "BMW", "petrol")

# Print the colour of car2.
print(car2.colour)

# Print the car2 object itself. This will show the object memory location unless __str__ is defined.
print(car2)

