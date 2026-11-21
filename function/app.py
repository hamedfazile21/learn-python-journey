# ========================== Custom Function =============================


def hello(txt):
    print(txt)

hello("Hello World")

def calc(num):
    return num + 5

print(calc(10) , "------")

def calculate_total(total , tax):
    # docmentation
    """
    fucking good job
    """
    calc = total + tax
    return calc

print(calculate_total(200 , 20))

def not_work():
    pass

print(not_work())

def muti_para(*txts):
    """
        *txts is like ...par in js
    """
    for txt in txts:
        print(txt)

print(muti_para("Hamed" , "Mahmood" , "Mahsa"))

def global_var():
    global name
    name= "Hamed"
global_var()
print(name)

# ======================= Built in Function ==============================
list_var = [1,2,3,4,5,6,7,8]
# length

print(len(list_var))


# sum 

print(sum(list_var))


# sorted

print(sorted(list_var))
