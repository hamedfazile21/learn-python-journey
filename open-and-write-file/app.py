


file1 = open('./file.txt', "r")

print(file1)


with open("./file.txt") as file2:
    file_stuff = file2.readlines()
    print(file_stuff)
    print(file_stuff[0])

    for line in file_stuff:
        print(line)
    

# print(file1.closed)
# print(file_stuff)



# write a file

with open('./file2.txt','w') as write_file:
    write_file.write("My Name is Hamed")
    

with open('./file2.txt' , "a") as add_text:
    add_text.write('\nthis is from other with')


# write a file base on another file
with open('./file2.txt' , "r") as copy_file:
    with open("./file3.txt" , "w") as write_file:
        for line in copy_file:
            write_file.write(line)
