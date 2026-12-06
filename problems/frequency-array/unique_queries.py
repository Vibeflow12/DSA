import sys

input = sys.stdin.buffer.readline
n = int(input())
freq = [0] * 1000001


def unique_queriesn(n):
    unique_count = 0
    for i in range(n):
        query = input().split()
        m = query[0]
        # print(query)

        if m == "+":
            q = int(query[1])
            if freq[q] == 0:
                unique_count += 1
            freq[q] += 1
        elif m == "-":
            q = int(query[1])
            if freq[q] > 0:
                if freq[q] == 1:
                    unique_count -= 1
                freq[q] -= 1
        elif m == "?":
            print(unique_count)


unique_queriesn(n)

# https://codeforces.com/group/DNruwPkRNA/contest/728252/problem/H
# # TIME COMPLEXITY
# O(Q) or O(queries)
#
# SPACE COMPLEXITY
# O(M) or O(1000001)
