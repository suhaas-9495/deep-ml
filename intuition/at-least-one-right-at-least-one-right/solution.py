def pass_at_k(tries, correct, k):
    wrong = tries - correct
    if wrong < k:
        return 1.0

    prob_all_wrong = 1.0
    for i in range(k):
        prob_all_wrong *= (wrong - i) / (tries - i)

    return 1.0 - prob_all_wrong