#This program is made to solve problms like
#distance equals square root of (x2-x1) to the power of 2 + y2-y1 to the power of 2
#importing the math library to do the neccesary computations
import math 
#variables
x1 = int(input("enter x1: "))
x2 = int(input("enter x2: "))
y1 = int(input("enter y1: "))
y2 = int(input("enter y2: "))
#equation shortcuts to make the code less complicated
x3 = x2-x1 
y3= y2-y1 
#final solution for the answer
d = math.sqrt(math.pow(x3 , 2) + math.pow(y3 , 2))
print (d)

#1 it helped by making coding easier for mathematics
#2. Yes, because it showed the ways to use xponents and etc
#3. Indeed as because without it , iw ould have to use more complicated methods