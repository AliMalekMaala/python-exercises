response_time = 2.1
correct = True

if correct is True:
    if response_time > 5:
        print("SLOW")
    else:
        print("PASS")
elif correct is False:
    print("FAIL")
    