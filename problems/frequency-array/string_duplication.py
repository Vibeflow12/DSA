n = input()
str_arr = [0] * 26
found = False


def string_duplication(n, str_arr, found):
    for i in range(len(n)):
        idx = ord(n[i]) - ord("a")
        str_arr[idx] += 1

    for i in range(26):
        if str_arr[i] > 1:
            char = chr(i + ord("a"))
            print(char, end="")
            found = True

    if found != True:
        print(-1)


string_duplication(n, str_arr, found)


# https://codeforces.com/group/DNruwPkRNA/contest/728252/problem/D
#
# TIME COMPLEXITY
# O(N)
#
# SPACE COMPLEXITY
# O(1)
