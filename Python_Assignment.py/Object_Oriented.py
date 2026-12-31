#Example 1
class MyClass: 
    def __init__(self, name): 
        self.name = name 
    def greet(self): 
        print("Hello, " + self.name + "!") 

# Creating an object of the class 
obj = MyClass("Nayan") 

# Accessing attributes and calling methods of the object 
print("Object created! object name: ", obj.name) 
print("\nCalling greet function through object \n")

obj.greet()