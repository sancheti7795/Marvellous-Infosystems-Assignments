import Question2

def main():
    No = int(input("Enter a number : "))

    Ans = Question2.Factors(No)

    print("Factors are : ")
    for i in Ans:
        print(i,end=" ")

if __name__ == "__main__":
    main()