def Factors(No):
    Result = []

    for i in range(1,No+1,1):
        if(No % i == 0):
            Result.append(i)

    return Result