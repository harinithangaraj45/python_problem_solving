#pattern printing

for i in range(5):
    for j in range(5):
        print("*",end=" ")
    print()
    
    
for i in range(1, 6):      # 1 to 5
    for j in range(1, i+1):  # start from 1
        print(j, end=" ")
    print()
    
for i in range(1,5):
    for j in range(i):
        print("*",end=" ")
    
