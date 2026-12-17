def pass_rate(passed,total):
    if total == 0:
        return None
    return passed/total*100

x = pass_rate(3,5) 
y = pass_rate(5,5) 
z = pass_rate(0,0)

print("x:",x)#expect : 60.0
print("y:",y)#expect : 100.0
print("z:",z)#expect : None