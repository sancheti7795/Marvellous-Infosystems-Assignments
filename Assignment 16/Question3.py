import Server3

def main():
    print("Enter two numbers : ")

    No1 = int(input())
    No2 = int(input())

    Result = Server3.Add(No1,No2)

    print("Addition is : ",Result)

if __name__ == "__main__":
    main()