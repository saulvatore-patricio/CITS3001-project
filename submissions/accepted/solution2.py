
def bottomUpApproach(str, amountZeros, amountOnes):
    numStr = len(str)

    count = []

    for i in str:
        zeros = i.count('0')
        ones = i.count('1')
        count.append((zeros, ones))
    
    # initialize dptable
    dptable = [[[0] * (amountOnes + 1) for _ in range(amountZeros + 1)] for _ in range(numStr + 1)]

    # similar to knapsack, loop backwards
    for i in range(numStr - 1, -1, -1):
        number_of_zeros, number_of_ones = count[i]
        points = len(str[i])

        for zeros in range(amountZeros + 1):
            for ones in range(amountOnes + 1):

                skip = -dptable[i + 1][zeros][ones]

                take = -99999

                if number_of_zeros <= zeros and number_of_ones <= ones:
                    take = (points - dptable[i+1][zeros - number_of_zeros][ones - number_of_ones])

                dptable[i][zeros][ones] = max(skip,take)
    return dptable[0][amountZeros][amountOnes] >= 0

a,b,c = map(int, input().split())
lis = []
for i in range(a):
    x = str(input())
    lis.append(x)

print(bottomUpApproach(lis, b,c))          