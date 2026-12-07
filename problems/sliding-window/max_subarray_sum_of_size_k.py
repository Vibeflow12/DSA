n, k = map(int, input().split())
arr = list(map(int, input().split()))


def max_subarray_sum_of_size_k(n, k):
    window_sum = sum(arr[0:k])
    max_sum = window_sum

    for i in range(k, n):
        outgoing = arr[i - k]
        incoming = arr[i]
        window_sum = window_sum - outgoing + incoming
        max_sum = max(max_sum, window_sum)
    print(max_sum)


max_subarray_sum_of_size_k(n, k)

# https://codeforces.com/group/DNruwPkRNA/contest/698784/problem/A
# TIME COMPLEXITY
# O(N)
#
# SPACE COMPLEXITY
# O(1)
