import sys

input = sys.stdin.buffer.readline
n = int(input())
freq = [0] * 1000001


def altelast_twice_queries(n):
    count = 0
    for i in range(n):
        query = input().decode().split()
        m = query[0]

        if m == "1":
            q = int(query[1])
            if freq[q] == 1:
                count += 1
            freq[q] += 1
        elif m == "2":
            q = int(query[1])
            if freq[q] > 0:
                if freq[q] == 2:
                    count -= 1
                freq[q] -= 1
        elif m == "3":
            print(count)


altelast_twice_queries(n)

# https://codeforces.com/group/DNruwPkRNA/contest/728252/problem/K
## TIME COMPLEXITY
# O(Q) or O(queries)
#
# SPACE COMPLEXITY
# O(M) or O(1000001)
