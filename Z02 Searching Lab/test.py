
# Question 1: Integer Square Root
#
# Given a non-negative integer x, find the largest integer
# whose square is less than or equal to x.
#
# You must solve this using binary search.
# Do not use math.sqrt(), **0.5, or other square root functions.
#
# Examples:
# x = 16 -> return 4
# x = 20 -> return 4
# x = 8  -> return 2
# x = 0  -> return 0
#
# Required time complexity: O(log x)


def integer_sqrt(x):
    # Write your code here
    low, high = 0, x
    

    while low < high:
        mid = (low + high) // 2
        if mid*mid > x:
            high = mid - 1
        else:
            low = mid + 1
    return high




# Question 2: Find Minimum in Rotated Sorted Array
#
# You are given an array originally sorted in ascending order.
# However, the array has been rotated an unknown number of times.
#
# Find and return the smallest element in the array.
#
# All elements are unique.
#
# Examples:
# arr = [4, 5, 6, 7, 0, 1, 2] -> return 0
# arr = [3, 4, 5, 1, 2]       -> return 1
# arr = [1, 2, 3, 4, 5]       -> return 1
# arr = [2, 1]                -> return 1
#
# Required time complexity: O(log n)


def find_minimum(arr):
    # Write your code here
    low, hih  = 0, len(arr) - 1

    while low < hih:

        mid = (lwo+hih) // 2
        
        if arr[mid] > arr[right]:
            low = mid + 1
        
        else:
            high = mid # becaseu it might be the aswer
    
    return low



# Question 3: Search in Rotated Sorted Array
#
# Given a sorted array that has been rotated an unknown
# number of times, find the index of a target value.
#
# Return -1 if the target does not exist.
#
# All elements are unique.
#
# Examples:
# arr = [4, 5, 6, 7, 0, 1, 2], target = 0
# return 4
#
# arr = [4, 5, 6, 7, 0, 1, 2], target = 3
# return -1
#
# arr = [3, 1], target = 1
# return 1
#
# Required time complexity: O(log n)


def search_rotated(arr, target):
    # Write your code here

    #a half will alwasy be sorted no matter what
    low, high = 0, len(arr) - 1

    while low <= high:
        mid = (low + high) // 2

        if arr[mid] == target:
            return mid

        # STEP 1: Check which half is sorted
        if arr[low] <= arr[mid]:  # Left half is sorted

            # Check if target is within the sorted left half
            if arr[low] <= target < arr[mid]:
                high = mid - 1  # Target is on the left
            else:
                low = mid + 1   # Target must be on the right

        else:  # Right half is sorted

            # Check if target is within the sorted right half
            if arr[mid] < target <= arr[high]:
                low = mid + 1   # Target is on the right
            else:
                high = mid - 1  # Target must be on the left
    return -1





# Question 4: Find the Single Element
#
# Given a sorted array where every element appears
# exactly twice except for one element that appears once,
# find and return that single element.
#
# You must use binary search.
#
# Examples:
# arr = [1, 1, 2, 3, 3, 4, 4, 8, 8]
# return 2
#
# arr = [3, 3, 7, 7, 10, 11, 11]
# return 10
#
# arr = [1, 1, 2]
# return 2
#
# arr = [5]
# return 5
#
# Required time complexity: O(log n)
# Required space complexity: O(1)


def single_element(arr):
    # Write your code here
    
    # 0 and 1, 2 and 3 but the sinle one will throw it off 
    low, high = 0, len(arr) - 1

    while low < high:
        mid = (low + high) // 2
        if mid % 2 == 1:
            mid -= 1
        
        if arr[mid] == arr[mid+1]:
            low = mid + 2
        else:
            mid = high
        
    return high






# Question 5: Minimum Eating Speed
#
# A monkey has several piles of bananas.
# piles[i] represents the number of bananas in pile i.
#
# The monkey eats at a speed of k bananas per hour.
#
# Each hour:
# - The monkey chooses ONE pile to eat from.
# - It eats up to k bananas from that pile.
# - If fewer than k bananas remain, it finishes the pile.
# - It cannot start another pile during the same hour.
#
# Given h hours, find the MINIMUM integer eating speed k
# needed to finish all the bananas within h hours.
#
# Assume h >= len(piles) and every pile is positive.
#
# Examples:
# piles = [3, 6, 7, 11], h = 8
# return 4
#
# piles = [30, 11, 23, 4, 20], h = 5
# return 30
#
# piles = [30, 11, 23, 4, 20], h = 6
# return 23
#
# Required time complexity: O(n log M)
# where M is the largest pile size.


def min_eating_speed(piles, h):
    # Write your code here
    

    

