
def bottomUpApproach(bag, amountZeros, amountOnes):
    numBag = len(bag)

    count = []

    for i in bag:
        zeros = i.count('0')
        ones = i.count('1')
        count.append((zeros, ones))
    
    # initialize dptable
    dptable = [[[0] * (amountOnes + 1) for _ in range(amountZeros + 1)] for _ in range(numBag + 1)]

    # similar to knapsack, loop backwards
    for i in range(numBag - 1, -1, -1):
        number_of_zeros, number_of_ones = count[i]
        points = len(bag[i])

        for zeros in range(amountZeros + 1):
            for ones in range(amountOnes + 1):

                skip = -dptable[i + 1][zeros][ones]

                take = -99999

                if number_of_zeros <= zeros and number_of_ones <= ones:
                    take = (points - dptable[i+1][zeros - number_of_zeros][ones - number_of_ones])

                dptable[i][zeros][ones] = max(skip,take)
    return dptable[0][amountZeros][amountOnes] >= 0

m,z,o = map(int, input().split())
lis = []
for i in range(m):
    x = str(input())
    lis.append(x)

print(bottomUpApproach(lis, z,o))          