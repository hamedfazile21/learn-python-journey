# ========================== Custom Function =============================


def hello(txt):
    print(txt)

hello("Hello World")

def calc(num):
    return num + 5

print(calc(10) , "------")

def calculate_total(total , tax):
    calc = total + tax
    return calc

print(calculate_total(200 , 20))


# ======================= Built in Function ==============================
list_var = [1,2,3,4,5,6,7,8]
# length

print(len(list_var))


# sum 

print(sum(list_var))


# sorted

print(sorted(list_var))
