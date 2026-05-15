# Tribonacci Sequence Exercise 


## Instructions 

Write a Python function that generates the Tribonacci list up to a given maximum value.
In the Tribonacci list, each number is the sum of the previous three numbers.
Assume the list starts with:
0, 1, 1

The function should take one argument - an integer max_value and return a tuple which contains the list from 0 to the value which does not exceed the given limit.

Example
For input: 1000
Expected output: (0, 1, 1, 2, 4, 7, 13, 24, 44, 81, 149, 274, 504, 927)

## Proposed flowchart:

![Block diagram](images/tribonacci-block-diagram.png)

## Usage example:

    python3 tribonacci.py 

## Expected output:

    [0, 1, 1, 2, 2, 4, 7, 13, 24, 44, 81, 149, 274, 504, 927]

## To do 

Allow the tool to get and parse arguments so the user can provide the max_number they want to use. 
Implement tests using pytest. 