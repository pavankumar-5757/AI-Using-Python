def selection_sort(arr, n):
    for i in range(n - 1):
        min_idx = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
        if min_idx != i:
            temp = arr[i]
            arr[i] = arr[min_idx]
            arr[min_idx] = temp
    for i in range(n):
        print(arr[i], end = " ")
arr = [5, 3, 8, 2, 1]
selection_sort(arr, len(arr))