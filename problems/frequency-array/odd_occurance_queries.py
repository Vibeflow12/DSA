import sys

input = sys.stdin.buffer.readline
n = int(input())
freq = [0] * 1000001


def is_even(x):
    return x % 2 == 0


def odd_occurance_queries(n):
    count = 0
    for i in range(n):
        query = input().decode().split()
        m = query[0]

        if m == "1":
            q = int(query[1])
            if is_even(freq[q]):
                count += 1
            else:
                count -= 1
            freq[q] += 1
        elif m == "2":
            q = int(query[1])
            if freq[q] > 0:
                if is_even(freq[q]):
                    count += 1
                else:
                    count -= 1
                freq[q] -= 1
        elif m == "3":
            print(count)


odd_occurance_queries(n)

# https://codeforces.com/group/DNruwPkRNA/contest/728252/problem/L
## TIME COMPLEXITY
# O(Q) or O(queries)
#
# SPACE COMPLEXITY
# O(M) or O(1000001)
