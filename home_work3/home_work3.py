def max_piece_length(lengths, k):
    if not lengths or k <= 0:
        return 0
    left = 1
    right = max(lengths)
    answer = 0
    while left <= right:
        mid = (left + right) // 2
        pieces = 0
        for length in lengths:
            pieces += length // mid
        if pieces >= k:
            answer = mid
            left = mid + 1
        else:
            right = mid - 1
    return answer


lengths = [10, 15, 20]
k = 5
print(max_piece_length(lengths, k))