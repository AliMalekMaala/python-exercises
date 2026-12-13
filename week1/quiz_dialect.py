count_A = 0
count_O = 0

for i in range(1,5):
    Arabic = input("Reply "+ str(i) +" in Arabic? (y/n): ")
    if Arabic == "y":
        count_A = count_A + 1
    else:
        count_O = count_O + 1
    

print("Arabic:",count_A)
print("Other:",count_O)
if count_A == 4:
        print("All Arabic")