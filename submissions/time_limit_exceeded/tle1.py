# missing caching causes complexity to be exponential

def naiveTopDownApproach(bag, amountZeros, amountOnes):
    count = []

    for i in bag:
        zeros = i.count('0')
        ones = i.count('1')
        count.append((zeros,ones))
 
    def topDownDp(index, zerosRemaining, onesRemaining):

        if index == len(bag):
            return 0
        
        number_of_zeros, number_of_ones = count[index]

        skip = -topDownDp(index + 1, zerosRemaining, onesRemaining)

        take = -99999999

        if number_of_zeros <= zerosRemaining and number_of_ones <= onesRemaining:
            points = number_of_zeros + number_of_ones

            take = points - topDownDp(index + 1, zerosRemaining - number_of_zeros, onesRemaining - number_of_ones)

        return max(skip, take)
    
    return topDownDp(0, amountZeros, amountOnes) >= 0

m,z,o = map(int, input().split())
lis = []
for i in range(m):
    x = str(input())
    lis.append(x)

print(naiveTopDownApproach(lis, z,o)) 