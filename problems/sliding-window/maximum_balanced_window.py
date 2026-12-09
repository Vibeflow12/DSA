n, k = map(int, input().split())
arr = list(map(int, input().split()))


def maximum_balanced_window(n, k, arr):
    one_count = 0

    for i in range(k):
        if arr[i] == 1:
            one_count += 1

    max_ones = min(k, one_count + 1)

    for i in range(k, n):
        if arr[i - k] == 1:
            one_count -= 1

        if arr[i] == 1:
            one_count += 1

        current_max = min(k, one_count + 1)

        max_ones = max(max_ones, current_max)

    return max_ones


print(maximum_balanced_window(n, k, arr))


# https://codeforces.com/group/DNruwPkRNA/contest/698784/problem/D
#
# TIME COMPLEXITY
# O(N)
#
# SPACE COMPLEXITY
# O(1)
