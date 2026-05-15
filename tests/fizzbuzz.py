import sys 

def is_divisible_by_3_and_5(i):
    return i % 3 == 0 and i % 5 == 0

def is_divisible_by_3(i):
    return i % 3 == 0

def is_divisible_by_5(i):  
    return i % 5 == 0

def main():
    n = 15
    for i in range(1, n + 1):  
        if is_divisible_by_3_and_5(i):
            print("FizzBuzz")
        elif is_divisible_by_3(i):
            print("Fizz")
        elif is_divisible_by_5(i):
            print("Buzz")   
        else:
            print(i)

if __name__ == "__main__":
    main()  
    