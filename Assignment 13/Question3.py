import Number

def main():
    No = int(input("Enter number : "))

    Result = Number.ChkPerfect(No)

    if(Result):
        print("Perfect number")
    else:
        print("Not a perfect number")

if __name__ == "__main__":
    main()