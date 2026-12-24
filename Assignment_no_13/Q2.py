#write a program which accepts radius of circle and prints area of circle. 

def area(radius):
    Ans = 3.14 * radius * radius
    print("area of circle is:",Ans)


def main():
    radius = int(input("enter radius:"))
    area(radius)


if __name__ == "__main__":
    main()



#Output
#enter radius:5
# area of circle is:78.5
    
