def minimum_rotated(arr):
    left, right = 0, len(arr) - 1

    while low <= high:
        mid = (low + high) // 2

        if arr[mid] > arr[right]:
            low = mid + 1
        elif arr[mid] < arr[right]:
            high = mid -1
        else:
            return mid 