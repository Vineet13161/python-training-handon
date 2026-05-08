""" while True:
    num = input("Enter a number: ")
    try:
        num = int(num)
        break
    except:
        print("That's not a valid number - try again")

square = num ** 2
print("The square of", num, "is", square) """

total = 0

def f1():
    global total
    total += 1

def f2():
    global total
    total += 2
    raise Exception()
    f1()

def f3():
    global total
    total += 3
    f2()

try:
    f3()
    total += 5
except:
    total -= 1

print(total)