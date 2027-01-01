def SumFactors(No):
    Sum = 0

    for i in range(1,No):
        if(No % i == 0):
            Sum = Sum + i

    return Sum