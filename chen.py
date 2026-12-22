def insertion_sort(a):
    for i in range(1, len(a)):
        key = a[i]
        j = i-1
        while j>=0 and  key < a[j]:
            a[j+1] = a[j]
            j -= 1
        a[j+1] = key


list = [3,7,6,11,5,7,4,9,2,5,7]
insertion_sort(list)

print("Mảng sắp xếp tăng dần bằng thuật toán chèn: ")
for item in list:
    print(item," ", end="")

print()