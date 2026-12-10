import sys

input = sys.stdin.readline

n, k = map(int, input().split())
arr = list(map(int, input().split()))


def subarray_with_most_primes(n, k, arr):
    def is_prime(num):
        if num < 2:
            return False
        for i in range(2, int(num**0.5) + 1):
            if num % i == 0:
                return False
        return True

    count = 0
    for i in range(k):
        if is_prime(arr[i]) == True:
            count += 1

    max_count = count
    start_idx = 0

    for j in range(k, n):
        if is_prime(arr[j - k]) == True:
            count -= 1

        if is_prime(arr[j]) == True:
            count += 1

        if count > max_count:
            max_count = count
            start_idx = j - k + 1

    print(*arr[start_idx : start_idx + k])


subarray_with_most_primes(n, k, arr)

# https://codeforces.com/group/DNruwPkRNA/contest/698784/problem/E
# TIME COMPLEXITY
# O(N ✓M  )
#
# SPACE COMPLEXITY
# O(k)
