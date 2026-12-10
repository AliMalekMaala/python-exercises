time = float(input("Time: "))
answer = input ("y or n: ")
if answer == "y":
    correct = True
else:
    correct = False

if  not correct or time > 10:
    print("FAIL")
elif time > 5:
    print("SLOW")
else:
    print("PASS")