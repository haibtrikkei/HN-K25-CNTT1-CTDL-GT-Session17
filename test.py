def bubble_sort_dem(a):
    dem = 0
    for end in range(len(a) - 1, 0, -1):
        swapped = False
        for j in range(end):
            dem += 1
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
            swapped = True
        if not swapped:
            break
    return dem

print(bubble_sort_dem([10, 13, 14, 29, 37]))

"""
(end chạy từ 4 -> 1)
end = 4:
    swapped = False
    j chạy từ 0 -> 3:
        + j = 0:
            dem = 1
            swapped = True
    => dem = 4
"""