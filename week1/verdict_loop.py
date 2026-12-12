
again = "y"
while again != "n":
    time = float(input("Time? "))
    answer = input("correct? (y/n) ")

    correct = answer == "y"
    if  not correct or time > 10:
        print("FAIL")
    elif time > 5:
        print("SLOW")
    else:
        print("PASS")

    again = input("Another? (y/n) ") 
print("Bye")