import math
def minimax(depth, index, isMax, scores, height):
    if depth == height:
        return scores[index]
    if isMax:
        return max(
            minimax(depth + 1, index * 2, False, scores, height),
            minimax(depth + 1, index * 2 + 1, False, scores, height)
        )
    else:
        return min(
            minimax(depth + 1, index * 2, True, scores, height),
            minimax(depth + 1, index * 2 + 1, True, scores, height)
        )
n = int(input("Enter number of leaf nodes (4, 8, 16...): "))

scores = []
print("Enter the leaf node values:")
for i in range(n):
    scores.append(int(input()))
height = int(math.log2(n))
result = minimax(0, 0, True, scores, height)
print("Best score:", result)
