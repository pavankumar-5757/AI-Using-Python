def insertion_sort(arr, n):
    for i in range(n):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    for i in range(n):
        print(arr[i], end = " ")
arr = [5, 3, 8, 2, 1]
insertion_sort(arr, len(arr))