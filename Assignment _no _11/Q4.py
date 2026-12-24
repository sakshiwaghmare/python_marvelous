#Writa a program which accepts one number and prints reverse of that number.

def reverse(No):
    rev = 0
    while (No > 0):
        digit = No % 10
        rev = rev * 10 + digit
        No = No // 10

    print("reverse is:", rev)
reverse(123)    

#Output 
#reverse is : 321

        