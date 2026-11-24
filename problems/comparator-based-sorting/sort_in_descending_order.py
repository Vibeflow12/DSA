n = int(input())
arr = list(map(int, input().split()))


def merge(left, right):
    result_1 = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):
        if left[i] >= right[j]:
            result_1.append(left[i])
            i += 1
        else:
            result_1.append(right[j])
            j += 1

    while i < len(left):
        result_1.append(left[i])
        i += 1

    while j < len(right):
        result_1.append(right[j])
        j += 1

    return result_1


def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2

    left = arr[:mid]
    right = arr[mid:]

    left = merge_sort(left)
    right = merge_sort(right)

    return merge(left, right)


sorted_arr = merge_sort(arr)
print(*sorted_arr)

# https://codeforces.com/group/DNruwPkRNA/contest/727651/problem/A
# TIME COMPLEXITY
# O(N LOG N)
#
# # SPACE COMPLEXITY
# O(N)
