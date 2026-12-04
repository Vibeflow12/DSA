import sys

input = sys.stdin.buffer.readline

n = int(input())
arr = list(map(int, input().split()))
freq = [0] * 100001


def array_duplicates(n, arr, freq):
    for i in arr:
        freq[i] += 1

    found = False

    for i in range(1, 100001):
        if freq[i] > 1:
            print(i, end=" ")
            found = True

    if not found:
        print(-1)


array_duplicates(n, arr, freq)


# https://codeforces.com/group/DNruwPkRNA/contest/728252/problem/E
# TIME COMPLEXITY
# O(N+ 10^5)
#
# SPACE COMPLEXITY
# O(10^5)
