import Common

def main():
    Data = []
    Size = int(input("Enter the number of elements : "))

    print("Please enter the strings : ")

    for i in range(Size):
        Name = input()
        Data.append(Name)

    print("Input data : ",Data)

    FData = list(filter(Common.CheckLength,Data))
    print("Strings having length greater than 5 : ",FData)

if __name__ == "__main__":
    main()