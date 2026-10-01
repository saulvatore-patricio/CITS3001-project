
def bottomUpApproach(bag, amountZeros, amountOnes):
    numBag = len(bag)

    count = []

    # similar to top down approach, we first calculate all the zeros and ones available in each bag
    for i in bag:
        zeros = i.count('0')
        ones = i.count('1')
        count.append((zeros, ones))
    
    # initialize dptable for tabulation
    # three dimensional dptable dp[i][z][o] where i is which bag it is currently going through
    # z is the capacity left of zeros and o is the capacity of ones
    dptable = [[[0] * (amountOnes + 1) for _ in range(amountZeros + 1)] for _ in range(numBag + 1)]

    # similar to knapsack, loop backwards (as state at i depends on state i + 1)
    for i in range(numBag - 1, -1, -1):
        number_of_zeros, number_of_ones = count[i]
        points = len(bag[i])

        # we loop through every possible combination of remaining capacities.
        for zeros in range(amountZeros + 1):
            for ones in range(amountOnes + 1):

                # this passes the turn to the opponent. Is a negative as to express the future advantage
                # of the opponent's points in the perspective of the current player (same as top down)
                skip = -dptable[i + 1][zeros][ones]

                # set to any large negative number
                take = -99999

                # the playing player gains points after taking the bag, this also ends the current player's turn.
                # subtracted to give the next player's (or opponent's) optimal future advantage
                if number_of_zeros <= zeros and number_of_ones <= ones:
                    take = (points - dptable[i+1][zeros - number_of_zeros][ones - number_of_ones])

                # update dptable based on whichever action gives them a bigger advantage in the long run. 
                dptable[i][zeros][ones] = max(skip,take)

    # Player A starts first with the initial max capacities, therefore if it is greater than or equal to zero
    # player A has guaranteed a draw at the minimum.
    return dptable[0][amountZeros][amountOnes] >= 0

m,z,o = map(int, input().split())
lis = []
for i in range(m):
    x = str(input())
    lis.append(x)

print(bottomUpApproach(lis, z,o))          