

def get_verdict(correct,time,slow_limit=5):

    if not correct :
        return "FAIL"
    elif time > slow_limit:
        return "SLOW"
    else:
        return "PASS"
  
   

x = get_verdict(correct=True,time=3)
y = get_verdict(correct=True,time=7)
z = get_verdict(correct=True,time=7,slow_limit=10)
a = get_verdict(correct=False,time=2,slow_limit=10)
b = get_verdict(correct=True,time=5)
c = get_verdict(correct=True,time=12,slow_limit=10)

print("x:",x)
print("y:",y)
print("z:",z)
print("a:",a)
print("b:",b)
print("c:",c)