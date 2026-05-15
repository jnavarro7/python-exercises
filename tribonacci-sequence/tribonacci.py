# Write a Python function that generates the Tribonacci list up to a given maximum value.
# In the Tribonacci list, each number is the sum of the previous three numbers.
# Assume the list starts with:
# 0, 1, 1
#
# The function should take one argument - an integer max_value and return a tuple which contains the list from 0 to the value which does not exceed the given limit.
#
# Example
# For input: 1000
# Expected output: (0, 1, 1, 2, 4, 7, 13, 24, 44, 81, 149, 274, 504, 927)


def tribonacci(max_value):
    n1 = 0
    n2 = 1
    n3 = 1
    s = n1 + n2 + n3
    limit = max_value
    list = [n1, n2, n3]

    while limit >= s:
        list.append(s)
        s = n1 + n2 + n3
        # print (s)
        n1 = n2
        n2 = n3
        n3 = s

    return (list) 

def main():
    result = tribonacci(1000)
    print(result)

if __name__ == "__main__":
    main()