# This program checks if the first number is divisible by the second number and prints the result accordingly.
print("enter a (numerator):")
numn1 = int(input())
print("enter b (denominator):")
numn2 = int(input())
# Check if numn1 is divisible by numn2 and print the appropriate message and result.
if numn1 % numn2 == 0:
    print("number 1 is divisible by number 2 and the result is: " + str(numn1 // numn2))
else :
    print("number 1 is not divisible by number 2 and the result is: " + str(numn1 / numn2))
# The program ends here.