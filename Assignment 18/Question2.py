import Server2

def main():
    Data = []

    Size = int(input("Enter the number of elements : "))

    print("Please enter the elements : ")

    for i in range(Size):
        No = int(input())
        Data.append(No)

    print("Input data : ",Data)

    Result = Server2.Maximum(Data)

    print("Maximum number is : ",Result)

if __name__ == "__main__":
    main()