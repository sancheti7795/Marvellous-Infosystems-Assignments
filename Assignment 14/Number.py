Square = lambda No : No * No

Cube = lambda No : No ** 3

MaximumNumber = lambda No1,No2 : No1 if(No1 > No2) else No2

MinimumNumber = lambda No1,No2 : No1 if(No1 < No2) else No2

CheckEven = lambda No : (No % 2 == 0)

CheckOdd = lambda No : (No % 2 != 0)

CheckDivisible = lambda No : (No % 5 == 0)

Add = lambda No1,No2 : No1 + No2

Multiply = lambda No1,No2 : No1 * No2

Maximum = lambda No1,No2,No3 : No1 if(No1 > No2 and No1 > No3) else (No2 if(No2 > No3) else No3)