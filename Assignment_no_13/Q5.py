#write a program whch accepts marks and display grade.
#condition example:
#>=75 - distinction
#>=60 - first class
#>=50 - second class
#<=50 - fail


def DisplayGrade(Marks):
    if(Marks >= 75):
        print("Distinction")
    elif(Marks >= 60):
        print("First Class")
    elif(Marks >= 50):
        print("Second Class")
    else:
        print("Fail")

def main():
    Marks = int(input("enter Marks :"))
    DisplayGrade(Marks)     


if __name__ == "__main__":
    main()    

#Output
# enter marks: 80
# distinction                         