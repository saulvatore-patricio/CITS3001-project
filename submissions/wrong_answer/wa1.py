# Greedy implementation (incorrect)

def greedy_implementation(bag, amountZeros, amountOnes):
    zero_cap = amountZeros
    one_Cap = amountOnes

    player_A, player_B = 0,0
    # since we assume player A always goes first, we set player A's turn to True
    # in this implementation we will also need to take note who's turn it is every time
    player_A_turn = True

    for i in bag:
        numberZeros = i.count('0')
        numberOnes = i.count('1')

    # greedily take most immediate points
    # as long as there is space in the capacity

    # the main reason greedy is wrong here is because there are two options given to both players, to skip or take
    # greedy will always take as long as there is enough capacity and only skips when there is not enough capacity
    # this is not "optimal" play as this doesn't give the best final score difference at the end of the game
        if numberZeros <= zero_cap and numberOnes <= one_Cap:
            points = numberZeros + numberOnes

            zero_cap -= numberZeros
            one_Cap -= numberOnes

            # depending on who's turn it is, add points to the player's turn
            if player_A_turn:
                player_A += points
            else:
                player_B += points
        
        # skipping ends current player's turn
        player_A_turn = not player_A_turn

    # the returning condition is if player A's points is greater than or equal to player B's points
    # this equates to if player A can at least guarantee a draw.
    return player_A >= player_B

m,z,o = map(int, input().split())
lis = []
for i in range(m):
    x = str(input())
    lis.append(x)

print(greedy_implementation(lis, z,o)) 