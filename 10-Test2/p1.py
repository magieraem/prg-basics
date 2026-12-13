# A k Q J T
def player_sum(player):
    total = 0
    for card in player:
        if card in "AKQJT":
            total += 10
        else:
            total += int(card)
    return total
def f(player1, player2):
    return player_sum(player1) >= player_sum(player2)

if __name__ == "__main__":
    print(f("9532", "K8"))