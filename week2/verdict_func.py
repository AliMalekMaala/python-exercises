

def get_verdict(correct,response_time):

    if not correct :
        return "FAIL"
    elif response_time > 5:
        return "SLOW"
    else:
        return "PASS"
  
   

x = get_verdict(True,3)
y = get_verdict(True,12)
z = get_verdict(False,3)

print("x:",x)
print("y:",y)
print("z:",z)