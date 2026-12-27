import Common

def main():
    Data = []
    Size = int(input("Enter the number of elements : "))

    print("Please enter the elements : ")

    for i in range(Size):
        No = int(input())
        Data.append(No)

    print("Input data : ",Data)

    MData = list(map(Common.Square,Data))
    print("Squares : ",MData)

if __name__ == "__main__":
    main()