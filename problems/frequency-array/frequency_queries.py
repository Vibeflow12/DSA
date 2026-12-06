import sys

input = sys.stdin.buffer.readline
n = int(input())
freq = [0] * 1000001


def frequency_queries(n):
    for i in range(n):
        query = input().decode().split()
        m = query[0]

        if m == "1":
            q = int(query[1])
            freq[q] += 1
        elif m == "2":
            q = int(query[1])
            if freq[q] > 0:
                freq[q] -= 1
        elif m == "3":
            # q = int(query[2])
            if freq[int(query[1])] == freq[int(query[2])]:
                print("YES")
            else:
                print("NO")


frequency_queries(n)

# https://codeforces.com/group/DNruwPkRNA/contest/728252/problem/J#
## TIME COMPLEXITY
# O(Q) or O(queries)
#
# SPACE COMPLEXITY
# O(M) or O(1000001)
