class Student:
    school="Afghan Tourke"
    def __init__(self , name , age):
        self.name = name
        self.age = age
    def __str__(self):
        return f"Name : {self.name}"
    def __eq__(self , other):
        return self.name == other.name and self.age == other.age

    def interduce(self): 
        return f"My Name is {self.name} and I am {self.age} years old. I study at {self.school}"


student1 = Student("Hamed" , 18)
student2 = Student("Hamed" , 18)
        
print(student1 == student2)
print(student1.interduce())
print(student1.school)
# print(dir(Student))
