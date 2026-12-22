def selection_sort(arr):
    for i in range(len(arr)-1):
        k = i
        for j in range(i+1,len(arr)):
            if arr[j]<arr[k]:
                k = j
        if k != i:
            arr[k], arr[i] = arr[i], arr[k]
            
list = [3,7,6,4,5,7,4,6,2,5,7]
selection_sort(list)

print("Mảng sắp xếp tăng dần bằng thuật toán chọn trực tiếp: ")
for item in list:
    print(item," ", end="")

print()