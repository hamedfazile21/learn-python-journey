try:
    getfile=open('myfile','w')
    getfile.write("My name is Hamed")
    print("Test from try")

except IOError:
    print("Test IOError")
else:
    print("Test from else")
finally:
    print("Good job")



try:
    int("Hamed")
except:
    print("error from int")



# using Try- except 
try:
    # Attempting to divide 10 by 0
    result = 10 / 0
except ZeroDivisionError:
    # Handling the ZeroDivisionError and printing an error message
    print("Error: Cannot divide by zero")
# This line will be executed regardless of whether an exception occurred
print("outside of try and except block")


a = 1
try:
    b = int(input("Please enter a number to divide a: "))
    a = a / b
    print("Success a =", a)
except:
    print("There was an error")
