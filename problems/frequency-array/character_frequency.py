s = input()
char_arr = [0] * 26


def character_Frequency(s, char_arr):
    for i in range(0, len(s)):
        idx = ord(s[i]) - ord("a")
        char_arr[idx] += 1

    for i in range(26):
        if char_arr[i] > 0:
            char = chr(i + ord("a"))
            print(char + ":" + str(char_arr[i]))


character_Frequency(s, char_arr)

# https://codeforces.com/group/DNruwPkRNA/contest/728252/problem/A
#
# TIME COMPLEXITY
# O(N)
#
# SPACE COMPLEXITY
# O(1)
