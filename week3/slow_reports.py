times = [3, 12, 4, 15, 9]
times2 = [3, 12, 11, 15, 9]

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


print(slow_times(times))
print(slow_times(times2))
print(slow_times(times,5))
print(average([2,4,9]))
print(average([]))