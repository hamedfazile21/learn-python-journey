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
