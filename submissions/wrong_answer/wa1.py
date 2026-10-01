# Greedy implementation

def greedy_implementation(bag, amountZeros, amountOnes):
    zero_cap = amountZeros
    one_Cap = amountOnes

    player_A, player_B = 0,0
    player_A_turn = True

    for i in bag:
        numberZeros = i.count('0')
        numberOnes = i.count('1')

    # greedily take most immediate points
    # as long as there is space in the capacity
    if numberZeros <= zero_cap and numberOnes <= one_Cap:
        points = numberZeros + numberOnes

        zero_cap -= numberZeros
        one_Cap -= numberOnes

        if player_A_turn:
            player_A += points
        else:
            player_B += points
    
    # skipping ends current player's turn
    player_A_turn = False

    return player_A >= player_B