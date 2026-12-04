import sys

input = sys.stdin.buffer.readline

n = int(input())
arr = list(map(int, input().split()))
freq = [0] * 10001


def count_occurences(n, arr):
    for num in arr:
        freq[num] += 1

    for i in range(10001):
        if freq[i] > 0:
            print(i, freq[i])


count_occurences(n, arr)


# https://codeforces.com/group/DNruwPkRNA/contest/728252/problem/F#
# TIME COMPLEXITY
# O(N+M)
#
# SPACE COMPLEXITY
# O(M)
