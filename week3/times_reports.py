def slower(a,b):
    if a > b:
        return a
    else:
        return b

def slow_times(times, limit = 10):

    slow = []
    
    for n in times:
        if n > limit:
            slow.append(n)
    return slow

def average(times):
    count = 0
    ns = 0
    for n in times:
        count = count + 1
        ns = ns + n
    if count == 0:
        return None
    return ns/count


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
    print("Slow:",slow_times(saved))
    print("Average:",average(saved))
    print("Slowest:",slowest)
else:
    print("No times")

    
