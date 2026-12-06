arr = [2, 5, 8, 11, 15, 28, 49, 50]
key = 49
low = 0
high = len(arr)
ans = -1
while low < high:
    mid = low + (high - low) // 2
    if arr[mid] == key:
        ans = mid
        break
    elif arr[mid] < key :
        low = mid + 1
    else:
        high = mid - 1
if ans != -1:
    print(key, " found at index ", ans)
else:
    print(key, " is not present in the list")