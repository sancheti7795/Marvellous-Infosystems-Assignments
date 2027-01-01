import Server1

def main():
    print("Enter first number : ")
    No1 = int(input())

    print("Enter second number : ")
    No2 = int(input())

    Result = Server1.Add(No1,No2)
    print("Addition is : ",Result)

    Result = Server1.Sub(No1,No2)
    print("Subtraction is : ",Result)

    Result = Server1.Mult(No1,No2)
    print("Multiplication is : ",Result)

    Result = Server1.Div(No1,No2)
    print("Division is : ",Result)

if __name__ == "__main__":
    main()