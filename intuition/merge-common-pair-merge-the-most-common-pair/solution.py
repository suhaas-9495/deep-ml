def merge_once(tokens):
    if len(tokens) < 2:
        return list(tokens)

    counts = {}
    i = 0
    while i < len(tokens) - 1:
        pair = (tokens[i], tokens[i + 1])
        counts[pair] = counts.get(pair, 0) + 1
        if i + 2 < len(tokens) and tokens[i + 1] == tokens[i + 2] and tokens[i] == tokens[i + 1]:
            i += 2
        else:
            i += 1

    best_pair = max(counts, key=counts.get)

    result = []
    i = 0
    while i < len(tokens):
        if i < len(tokens) - 1 and (tokens[i], tokens[i + 1]) == best_pair:
            result.append(tokens[i] + tokens[i + 1])
            i += 2
        else:
            result.append(tokens[i])
            i += 1

    return result