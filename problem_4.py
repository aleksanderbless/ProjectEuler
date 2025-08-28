largest_num = 0

def is_palindrome(num):
    return num == num[::-1]

for i in range(1000):
    for e in range(1000):
        num = (999 - i)*(999 - e)
        palindrome = is_palindrome(str(num))
        if palindrome == True:
            if num > largest_num:
                largest_num = num
        #print(largest_num)

print(largest_num)

"""
906609
"""