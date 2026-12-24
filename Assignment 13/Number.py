def ChkPerfect(No):
    Sum = 0

    for i in range(1,No,1):
        if(No % i == 0):
            Sum = Sum + i

    if(Sum == No):
        return True
    else:
        return False


def Binary(No):
    Result = ""

    while(No > 0):
        Digit = No % 2
        Result = str(Digit) + Result
        No = No // 2

    return Result