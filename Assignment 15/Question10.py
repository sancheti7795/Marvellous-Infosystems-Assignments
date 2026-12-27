import Common

def main():
    Data = []
    Size = int(input("Enter the number of elements : "))

    print("Please enter the elements : ")

    for i in range(Size):
        No = int(input())
        Data.append(No)

    print("Input data : ",Data)

    FData = list(filter(Common.CheckEven,Data))

    print("Even numbers are : ",FData)
    print("Count of even numbers is : ",len(FData))

if __name__ == "__main__":
    main()