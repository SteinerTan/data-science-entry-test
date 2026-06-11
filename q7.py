class Car:  #Name is car, class is class
    """
    Task 1
    - Define a class named Car with attributes: make, model, year
    - Initialize these attributes in the __init__ method
    - Add a method named describe_car() that prints information about the car as "Year Make Model"
    """
    def __init__(self,make,model,year):     #Initialize class - Explain what attributes and values are assigned  (To find out what is self)
        self.make = make   #Attribute 1
        self.model = model
        self.year = year

    def describe_car(self): 
        print(self.make,self.model,self.year)

# Task 2
# Create an instance of the Car class with the following attributes and call describe_car method:
# - Make: Toyota, Model: Corolla, Year: 2020

BMY = Car ('TOYOTA',"Corolla",2020)  #Properties of car BMY (Brand,Model,Year)
BMY.describe_car()





