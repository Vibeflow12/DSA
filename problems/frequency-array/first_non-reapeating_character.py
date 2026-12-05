arr = list(input())
freq = [0] * 26


def first_non_reapeating_character(arr):
    for i in range(len(arr)):
        idx = ord(arr[i]) - ord("a")
        freq[idx] += 1

    found = False

    for i in range(len(arr)):
        idx = ord(arr[i]) - ord("a")
        if freq[idx] == 1:
            print(arr[i])
            found = True
            break

    if found == False:
        print(-1)


first_non_reapeating_character(arr)

# https://codeforces.com/group/DNruwPkRNA/contest/728252/problem/G
# TIME COMPLEXITY
# O(N)
#
# SPACE COMPLEXITY
# O(1)
