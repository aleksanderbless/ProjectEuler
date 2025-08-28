count = 3
sum = 0

while count < 1000:
    if count % 3 == 0 or count % 5 == 0:
        sum += count
    count += 1

print('The count is: ' + str(count))
print('The sum is: ' + str(sum))

"""The sum is: 233168"""