from functools import cache

def topDownApproach(bag, amountZeros, amountOnes):
    count = []

    # we first count how many zeros and ones are available in each bag to avoid string processing during DP
    for i in bag:
        zeros = i.count('0')
        ones = i.count('1')
        count.append((zeros,ones))
 
    @cache # memoization
    def topDownDp(index, zerosRemaining, onesRemaining):
        
        # base case for when there are no more bags, therefore no points to be gained
        if index == len(bag):
            return 0
        
        number_of_zeros, number_of_ones = count[index]

        # now the player has two options, to skip or to take

        # if player skips, set value to negative let the current player know what their advantage/disadvantage will be (if they skip)
        skip = -topDownDp(index + 1, zerosRemaining, onesRemaining)

        # the other option is to take
        take = -99999999

        # only take if we have space for both zeros and ones
        if number_of_zeros <= zerosRemaining and number_of_ones <= onesRemaining:
            points = number_of_zeros + number_of_ones

            # we subtract here as both players play optimally. 
            # substracting tell the current player how many points will their advantage/disadvantage be if they take now
            take = points - topDownDp(index + 1, zerosRemaining - number_of_zeros, onesRemaining - number_of_ones)

        # returns best (optimal) play
        return max(skip, take)
    # returns if player A will at least guarantee a draw
    return topDownDp(0, amountZeros, amountOnes) >= 0

m,z,o = map(int, input().split())
lis = []
for i in range(m):
    x = str(input())
    lis.append(x)

print(topDownApproach(lis, z,o)) 