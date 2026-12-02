n = input()
num_arr = [0] * 10


def digit_frequency(n):
    for i in range(len(n)):
        idx = ord(n[i]) - ord("0")
        num_arr[idx] += 1

    print(*num_arr)


digit_frequency(n)

# https://codeforces.com/group/DNruwPkRNA/contest/728252/problem/B
#
# # TIME COMPLEXITY
# O(N)
#
# SPACE COMPLEXITY
# O(1)
