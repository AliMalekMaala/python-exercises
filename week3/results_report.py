results = [
    {"question" : "Where is my order?","time":3,"correct":True},
    {"question" : "Can I return it?","time":9,"correct": False},
    {"question" : "Do you deliver?","time":4,"correct":False},
    {"question" : "What are your hours?","time":5,"correct":True}
    ]

#for result in results:
#    print(result["question"],result["time"])


def total_questions(results):
    
    return len(results)

def slow_questions(results,limit = 4):
    slow = []
    for result in results:
        if int(result["time"]) > limit:
            slow.append(result["question"])
    return slow

def wrong_questions(results):
    wrong = []
    for result in results:
        if result["correct"] == False:
            wrong.append(result["question"])
    return wrong


def slowest_result(results):
    slowest = results[0]
    for result in results:
        if int(result["time"]) > int(slowest["time"]):
            slowest = result
    return slowest

total = total_questions(results)
print("Total:",total)

slow = slow_questions(results)
print("Slow:",slow)
#print(slow_questions(results,8))

wrong = wrong_questions(results)
print("Wrong:",wrong)

slowest = slowest_result(results)
print("Slowest:",slowest["question"],slowest["time"])