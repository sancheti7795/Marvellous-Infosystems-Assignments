def SumDigits(No):
    Sum = 0

    while(No > 0):
        Digit = No % 10
        Sum = Sum + Digit
        No = No // 10

    return Sum