def alphabeta(depth, index, isMax, scores, alpha, beta, height):

    if depth == height:
        return scores[index]

    if isMax:
        left = alphabeta(depth + 1, index * 2, False, scores, alpha, beta, height)
        alpha = max(alpha, left)

        right = alphabeta(depth + 1, index * 2 + 1, False, scores, alpha, beta, height)
        alpha = max(alpha, right)

        return alpha

    else:
        left = alphabeta(depth + 1, index * 2, True, scores, alpha, beta, height)
        beta = min(beta, left)

        right = alphabeta(depth + 1, index * 2 + 1, True, scores, alpha, beta, height)
        beta = min(beta, right)

        return beta

scores = list(map(int, input("Enter 4 leaf node values: ").split()))

result = alphabeta(0, 0, True, scores, -1000, 1000, 2)

print("Best Score:", result)
