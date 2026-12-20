

for i in range(1,5):
    for j in range(1,5):
        print("*", end=" ")
    print()
    
#END

print("*", end=" ")
print("*", end=" ")
print("*")

print()


num=1
for i in range(1,4): #rows
    for j in range(1,4): #colums
        print(num, end=" ")
        num += 1
    print()

print()

num=1
for i in range(1,6):
    for i in range(i):
        print(num, end=" ")
        num += 1
    print()

print()

for i in range(1,6):
    for i in range(i):
       print("*", end=" ")
    print()

print()

for i in range(5, 0, -1):
    for i in range(i):
       print("*", end=" ")
    print()