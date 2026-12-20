def get_verdict(correct,time,slow_limit=5):

    if not correct :
        return "FAIL"
    elif time > slow_limit:
        return "SLOW"
    else:
        return "PASS"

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



again = "y"
passed = 0
total = 0

while again != "n":
    time = float(input("Time? "))
    answer = input("correct? (y/n) ")

    correct = answer == "y"

    verdict = get_verdict(correct,time)
    print(verdict)
    if verdict == "PASS":
        passed = passed + 1
    total = total + 1
    

    again = input("Another? (y/n) ") 
report_line(passed,total)

print("Bye")