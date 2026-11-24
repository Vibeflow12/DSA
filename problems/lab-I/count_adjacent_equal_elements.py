n, q = map(int, input().split())
arr = list(map(int, input().split()))
c = [0] * (n - 1)
prefix_sum = [0] * (n - 1)


def count_adjacent_equal_elements(n, q, arr):
    if n == 1:
        for i in range(q):
            input()
            print(0)
        return

    for i in range(n - 1):
        if arr[i] == arr[i + 1]:
            c[i] = 1
        else:
            c[i] = 0

    prefix_sum[0] = c[0]
    for j in range(1, n - 1):
        prefix_sum[j] = prefix_sum[j - 1] + c[j]

    for i in range(q):
        l, r = map(int, input().split())
        count = 0

        if l == r:
            count = 0
        else:
            if l == 1:
                count = prefix_sum[r - 2]
            else:
                count = prefix_sum[r - 2] - prefix_sum[l - 2]

        print(count)


count_adjacent_equal_elements(n, q, arr)

# https://codeforces.com/group/DNruwPkRNA/contest/726841/problem/C
# TIME COMPLEXITY
# O(N + Q)
#
# SPACE COMPLEXITY
# O(N)

# prefix sum build on adjacent terms /neighbours
