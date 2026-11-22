n, q = map(int, input().split())
arr = list(map(int, input().split()))
binary_arr = [0] * (n - 1)
prefix_sum = [0] * (n - 1)


def is_array_sorted(n, q, arr):
    for i in range(n - 1):
        if arr[i] <= arr[i + 1]:
            binary_arr[i] = 1
        else:
            binary_arr[i] = 0

    prefix_sum[0] = binary_arr[0]
    for j in range(1, n - 1):
        prefix_sum[j] = prefix_sum[j - 1] + binary_arr[j]

    for i in range(q):
        l, r = map(int, input().split())

        if l == r:
            print("YES")
        else:
            if l == 1:
                count = prefix_sum[r - 2]
            else:
                count = prefix_sum[r - 2] - prefix_sum[l - 2]

            if count == r - l:
                print("YES")
            else:
                print("NO")


is_array_sorted(n, q, arr)

# https://codeforces.com/group/DNruwPkRNA/contest/726841/problem/B
# TIME COMPLEXITY
# O(N + Q)
#
# SPACE COMPLEXITY
# O(N)

# prefix sum build on adjacent terms /neighbours
