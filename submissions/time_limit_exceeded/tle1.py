# missing caching causes complexity to be exponential

# approach is exactly the same as the correct intended top-down approach
# but in this approach, no memoization is done, therefore, causing the recursion
# to recalculate states that have previously been recalculated causing an exponential increase in time complexity

def naiveTopDownApproach(bag, amountZeros, amountOnes):
    count = []

    # we first count how many zeros and ones are available in each bag to avoid string processing during DP
    for i in bag:
        zeros = i.count('0')
        ones = i.count('1')
        count.append((zeros,ones))
 
    def topDownDp(index, zerosRemaining, onesRemaining):

        # base case for when there are no more bags, therefore no points to be gained
        if index == len(bag):
            return 0
        
        number_of_zeros, number_of_ones = count[index]

        # now the player has two options, to skip or to take
        # if player skips, set value to negative let the current player know what their advantage/disadvantage will be (if they skip)
        skip = -topDownDp(index + 1, zerosRemaining, onesRemaining)

        take = -99999999

        # only if we have enough capacity remaining
        if number_of_zeros <= zerosRemaining and number_of_ones <= onesRemaining:
            points = number_of_zeros + number_of_ones
            
            # substracting tell the current player how many points will their advantage/disadvantage be if they take now
            take = points - topDownDp(index + 1, zerosRemaining - number_of_zeros, onesRemaining - number_of_ones)

        return max(skip, take)
    
    return topDownDp(0, amountZeros, amountOnes) >= 0

m,z,o = map(int, input().split())
lis = []
for i in range(m):
    x = str(input())
    lis.append(x)

print(naiveTopDownApproach(lis, z,o)) 