n, k = map(int, input().split())
s = input()

vowels = "aeiouAEIOU"

count = 0

for i in range(k):
    if s[i] in vowels:
        count += 1

result = [count]

for i in range(k, n):
    if s[i - k] in vowels:
        count -= 1

    if s[i] in vowels:
        count += 1

    result.append(count)

print(*result)

# https://codeforces.com/group/DNruwPkRNA/contest/698784/problem/B
# TIME COMPLEXITY
# O(N)
#
# SPACE COMPLEXITY
# O(N)
