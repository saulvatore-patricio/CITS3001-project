# Wrong DP recurrence implementation
from functools import cache

# Implementation is identical to the correct intended top-down solution
# the only difference here is that the recurrence is wrong
# this recurrence follows more of the traditional 0/1 Knapsack problem
# This highlights why using the 0/1 Knapsack recurrence would not work in a problem like this.
def topDownApproach(bag, amountZeros, amountOnes):
    count = []

    for i in bag:
        zeros = i.count('0')
        ones = i.count('1')
        count.append((zeros,ones))
 
    @cache
    def wrongTopDownDp(index, zerosRemaining, onesRemaining):

        if index == len(bag):
            return 0
        
        number_of_zeros, number_of_ones = count[index]

        # now the player has two options, to skip or to take

        # this treats the next player's advantage as the current player's advantage
        # for example, if player A skips a four point string, in the current incorrect version
        # in player A's perspective, this is a four point advantage for the player A
        # instead of a 4 point disadvantage for player A
        skip = wrongTopDownDp(index + 1, zerosRemaining, onesRemaining)

        # the other option is to take
        take = -99999999

        # only take if we have space for both zeros and ones
        if number_of_zeros <= zerosRemaining and number_of_ones <= onesRemaining:
            points = number_of_zeros + number_of_ones

            # same thing here
            # For example, if player A takes a string worth 2 points, which then gives player B the turn
            # and suppose player B is examining another string which is worth 4 points.
            # This incorrect implementation calculates 2 + 4 = 6 to belong to player A (essentially calculating player B's future
            # advantage into player A's)
            # This needs to a negation as using the example just now, 2 - 4 = -2 which gives player A a -2 disadvantage instead.
            take = points + wrongTopDownDp(index + 1, zerosRemaining - number_of_zeros, onesRemaining - number_of_ones)

        return max(skip, take)
    
    return wrongTopDownDp(0, amountZeros, amountOnes) >= 0

m,z,o = map(int, input().split())
lis = []
for i in range(m):
    x = str(input())
    lis.append(x)

print(topDownApproach(lis, z,o)) 