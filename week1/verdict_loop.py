
again = "y"
passed = 0
slow = 0
fail = 0
while again != "n":
    time = float(input("Time? "))
    answer = input("correct? (y/n) ")

    correct = answer == "y"
    if  not correct or time > 10:
        print("FAIL")
        fail = fail + 1
    elif time > 5:
        print("SLOW")
        slow = slow + 1
    else:
        print("PASS")
        passed = passed +1

    again = input("Another? (y/n) ") 
print("PASS: "+str(passed))
print("SLOW: "+str(slow))
print("FAIL: "+str(fail))
print("Bye")