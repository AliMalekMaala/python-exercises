def slower(a,b):
    if a > b:
        return a
    else:
        return b


time = float(input("Time: "))
c = 0
while time != 0:
    c = slower(time,c)
    time = float(input("Time: "))


if c > 0:
    print("Slowest:",c)
else:
    print("No times")

    
