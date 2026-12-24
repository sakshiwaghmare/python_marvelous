#Write a program which accepts one number and prints that many numbers in reverse.

def reverse(No):
    for i in range(No, 0, -1):
        print(i, end = " ")

reverse(5)        

#Output
#5 4 3 2 1