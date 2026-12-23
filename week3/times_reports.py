def slower(a,b):
    if a > b:
        return a
    else:
        return b


time = float(input("Time: "))
slowest = 0
saved = []
while time != 0:
    saved.append(time)
    slowest = slower(time,slowest)
    time = float(input("Time: "))
    

if slowest > 0:
    for value in saved:
        print("Saved:",value)
    print("Slowest:",slowest)
else:
    print("No times")

    
