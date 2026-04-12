from collections import Counter

# Thứ tự mạnh yếu
RANK_ORDER = {
    '2': 2, '3': 3, '4': 4, '5': 5,
    '6': 6, '7': 7, '8': 8, '9': 9,
    'T': 10, 'J': 11, 'Q': 12,
    'K': 13, 'A': 14
}

def evaluate_hand(cards):
    """
    cards: list dạng ['AH', 'KD', ...]
    return: (score, name)
    """

    ranks = [c[0] for c in cards]
    suits = [c[1] for c in cards]

    rank_values = sorted([RANK_ORDER[r] for r in ranks], reverse=True)
    count = Counter(ranks)

    values = sorted(count.values(), reverse=True)

    # =====================
    # CHECK HAND
    # =====================

    # 4 of a kind
    if 4 in values:
        return (7, "Four of a Kind")

    # Full house
    if 3 in values and 2 in values:
        return (6, "Full House")

    # Flush
    for s in suits:
        if suits.count(s) >= 5:
            return (5, "Flush")

    # Straight (đơn giản)
    unique_vals = sorted(set(rank_values), reverse=True)
    for i in range(len(unique_vals) - 4):
        if unique_vals[i] - unique_vals[i+4] == 4:
            return (4, "Straight")

    # 3 of a kind
    if 3 in values:
        return (3, "Three of a Kind")

    # 2 pair
    if values.count(2) >= 2:
        return (2, "Two Pair")

    # 1 pair
    if 2 in values:
        return (1, "One Pair")

    # High card
    return (0, "High Card")