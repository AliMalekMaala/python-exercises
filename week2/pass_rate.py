def pass_rate(passed,total):
    if total == 0:
        return None
    return passed/total*100

def report_line(passed,total):
    rate = pass_rate(passed,total) 
   
    if rate == None:
        print("No questions sent")
    else:
         print("Passed:",passed,"/",total,"->",rate,"%")

report_line(7,10)#expect 70.0
report_line(10,10)#expect 100.0
report_line(0,5)#expect 0.0
report_line(0,0)#expect No questions sent