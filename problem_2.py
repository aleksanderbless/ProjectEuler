i = 0
fibs = [1, 2]
count = 1
sum = 0

while i < 4*(10**6):
    i = fibs[count] + fibs[count-1]
    if i > 4*(10**6):
        break
    else:
        fibs.append(i)
        count += 1
        print(i)

for fib in fibs:
    if fib % 2 == 0:
        sum += fib

print('The sum of the even-valued terms is: ' + str(sum))

"""
The sum of the even-valued terms is: 4613732
"""