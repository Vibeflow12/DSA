n, k, t = map(int, input().split())
arr = list(map(int, input().split()))


def good_subarrays(n, k, t):
    count = 0

    sub_array_sum = sum(arr[0:k])

    if sub_array_sum >= k * t:
        count += 1

    for i in range(k, n):
        outgoing = arr[i - k]
        incomeing = arr[i]

        sub_array_sum = sub_array_sum - outgoing + incomeing

        if sub_array_sum >= k * t:
            count += 1

    print(count)


good_subarrays(n, k, t)

# https://codeforces.com/group/DNruwPkRNA/contest/698784/problem/C
#
# Multiply both sides by K:
#   sub_array sum / k X k >= T X K
#
# then k cancles on the left:
#   sub_array sum  >= K  X  T
#
# We can do this because the constraints guarantee that K >= 1, so K is positive. Multiplying by a positive number does not change the inequality direction.
#
# TIME COMPLEXITY
# O(N)
#
# SPACE COMPLEXITY
# O(1)
