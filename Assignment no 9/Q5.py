#Write a program which accepts one number and checks whether it is divisible by 3 and 5.


def Division(No):

    if No % 3 == 0 and No % 5 == 0:
        print("Division by 3 and 5")
    else:
        print("not Division by 3 and 5")

    
def main():
    Value = int(input("enter number:"))

    Division(Value)
    

if __name__ == "__main__":
       main()

       
#Output
#enter number : 15
#division by 3 and 5
