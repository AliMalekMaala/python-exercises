def average(total,count):
    if count == 0:
        return None
    x = total/count
    
    return x 

time = float(input("Time: ")) 
count = 0
total = 0
while time != 0:
    count = count +1
    total = time + total
    time = float(input("Time: "))
    
a= average(total,count)
if a == None:
     print("No times")
else:
     print("Average:",a)



   



