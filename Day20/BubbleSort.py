def bubble_sort(arr, n):
    for i in range(n - 1):
        for j in range(n - i - 1):
            if arr[j] > arr[j + 1]:
                temp = arr[j]
                arr[j] = arr[j + 1]
                arr[j + 1] = temp
    
    for i in range(n):
        print(arr[i], end = " ")

arr = [5, 3, 8, 2, 1]
bubble_sort(arr, len(arr))
