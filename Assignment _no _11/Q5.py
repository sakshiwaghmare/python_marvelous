#Write a program which accepts one number and checks whether it is palindrome or not.


def CheckPalindrome(No):
    Rev = 0
    for i in range(len(str(No))):
        Digit = No % 10
        Rev = Rev * 10 + Digit
        No = No // 10

    if(Rev == 121):
        print("Palindrome")
    else:
        print("Not Palindrome")

CheckPalindrome(121)        



#Output
#palindrome