s1 = input()
s2 = input()
char_arr = [0] * 26


def check_anagram(s1, s2, char_arr):
    if len(s1) != len(s2):
        print("NO")
    else:
        for i in range(len(s1)):
            idx = ord(s1[i]) - ord("a")
            char_arr[idx] += 1

        for i in range(len(s1)):
            idx = ord(s2[i]) - ord("a")
            char_arr[idx] -= 1

        for i in range(26):
            if char_arr[i] != 0:
                print("NO")
                break
        else:
            print("YES")


check_anagram(s1, s2, char_arr)

# https://codeforces.com/group/DNruwPkRNA/contest/728252/problem/C
