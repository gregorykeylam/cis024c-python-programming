"""
Filename: PowerRecursive.py
Author: Gregory Lam
Created: March 11, 2025
Description: A program that creates a recursive function to compute X^n.
"""

# Import statements
import time

# Calculate X to the Nth power
def Power(X,N):

    # If power is 0 then return 1
    if N == 0:
        return 1
    else:
    # Recursive portion of x^n
        return (X * Power(X, N-1))

if __name__ == '__main__':
    
    print ('\nThe following program calculate the result of f(x,n) = "x^n"')

    # Get user input for x
    xVal = input("\nEnter value for x:  ")
    xVal = float(xVal)        

    state = True
    while state == True:
    # Get user input for n
        nVal = input("\nEnter value for n:  ")
        nVal = int(nVal)
        if not (nVal % 2) == 0:
             print ("\nInput is NOT an even number!!!")
        elif nVal < 0:
            print ("\nInput is NOT a positive number!!!")
        else:
            state = False

    
    startTime=time.time()
    result = Power(xVal, nVal)
    endTime=time.time()
    elapsedTime = endTime - startTime
    print (f"\nResult of f(x,n) calculated as x^n:  {result}")
    print(f"Execution time (sec):  {elapsedTime}")

    newXVal = xVal * xVal
    newNVal = nVal / 2
    startTime=time.time()
    result = Power(newXVal, newNVal)
    endTime=time.time()
    elapsedTime = endTime - startTime
    print (f"\nResult of f(x,n) calculated as (x^2)^(n/2):  {result}")
    print(f"Execution time (sec):  {elapsedTime}")

    print ()