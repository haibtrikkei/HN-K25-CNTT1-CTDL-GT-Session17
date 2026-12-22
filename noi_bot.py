def bubble_sort_cach1(a):
    for i in range(len(a)-1):
        for j in range(len(a)-1, i, -1):
            if a[j]<a[j-1]:
                a[j-1], a[j] = a[j], a[j-1]

def bubble_sort_cach2(a):
    for i in range(len(a)-1,0,-1):
        swapped = False
        for j in range(i):
            if a[j]>a[j+1]:
                a[j], a[j+1] = a[j+1], a[j]
                swapped = True
        if not swapped:
            break

list = [3,7,6,4,5,7,4,6,2,5,7]
bubble_sort_cach1(list)

print("Mảng sắp xếp tăng dần bằng thuật toán nổi bọt cách 1 - Nổi từ cuối về đầu: ")
for item in list:
    print(item," ", end="")

print()

list1 = [0,7,2,4,1,7,4,6,2,3,7]
print("Mảng sắp xếp tăng dần bằng thuật toán nổi bọt cách 2 - Nổi từ đầu xuống cuối: ")
bubble_sort_cach2(list1)
for item in list1:
    print(item," ", end="")