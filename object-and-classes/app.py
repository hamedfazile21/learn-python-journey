class Student:
    def __init__(self , name , age):
        self.name = name
        self.age = age
    def interduce(self): 
        return f"My Name is {self.name} and I am {self.age} years old"


student1 = Student("Hamed" , 18)
        
print(student1.name)
print(student1.interduce())
print(dir(Student))
