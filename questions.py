# Question: Count Words in a Trie
# Given a trie, count the total number of complete words stored.
# Words that are prefixes of other words still count.
#
# Example:
# Words: ["cat", "car", "cart", "dog"]
# Output: 4
#
# Add this method to your existing Trie class.

def count_words(self, node):
    count = 0
    if node.is_end_of_word:
        count += 1
    
    child = node.first_child
    while child:
        count += count_words(child)
    
    return count

# Question: First Occurrence
# Given a sorted array with duplicates, find the index
# of the FIRST occurrence of target using O(log n) time.
# Return -1 if target does not exist.
#
# Example:
# arr = [1, 2, 2, 2, 4, 5]
# target = 2
# Output: 1

def first_occurrence(arr, target):
    low, high = 0, len(arr) - 1
    result = -1
    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == target and arr[mid] > target:
            result = mid
            high = mid - 1
        else:
            low = mid + 1
    return low


print(first_occurrence([1, 2, 2, 2, 4, 5], 2))  # 1
print(first_occurrence([1, 3, 5, 7], 4))        # -1

# Question: First Non-Repeating Character
# Given a string, return the first character
# that appears exactly once.
# Return None if no such character exists.
#
# Use your custom HashTable methods.
# Do not use Python dictionaries.
#
# Example:
# s = "aabbcde"
# Output: "c"

def first_unique(s):
    ht = HashTable
    for char in s:
        ht.hash_insert(char)
    
    for char in s:
        if ht.hash_get(char) == 1:
            return char
    
    return False
    

print(first_unique("aabbcde"))   # c
print(first_unique("aabb"))      # None
print(first_unique("leetcode"))  # l


# Question: Find Minimum in Rotated Sorted Array
# Given a sorted array that has been rotated,
# return its smallest element in O(log n) time.
# All elements are distinct.
#
# Example:
# arr = [7, 9, 12, 1, 3, 5]
# Output: 1

def find_min(arr):
    low, high = 0, len(arr) -1

    while low < high:
        mid = (lwo+high) // 2
        if arr[mid] > arr[high]:
            low = mid + 1
        elif:
            high = mid
        
    return high

print(find_min([7, 9, 12, 1, 3, 5]))  # 1
print(find_min([1, 2, 3, 4, 5]))      # 1
print(find_min([3, 4, 5, 1, 2]))      # 1

# Question: Count Words with Prefix
# Given a trie and a prefix, count how many stored
# words begin with that prefix.
# Return 0 if no words match.
#
# Example:
# Words: ["car", "cart", "cat", "dog", "care"]
# Prefix: "ca"
# Output: 4
#
# Add this method to your existing Trie class.

def count_prefix(self, prefix):
    node = self.root

    for char in prefix:
        child = node.find_chidl(char)
        if child is None:
            return False

    def dfs(node, prefix):
        if node.is_end_of_word:
            results.append(prefix)
        child = node.first_child
        while child:
            dfs(child, prefix +child.cahr)
            child = child.next_sibling
        
    dfs(node, prefix)
    return reuslts


# Question: Count Occurrences Using Binary Search
#
# Given a sorted array containing duplicates, return
# the number of times a target appears.
#
# You MUST use binary search.
# Time complexity must be O(log n).
#
# Hint: Think about the first and last occurrence.
#
# Example:
# arr = [1, 2, 2, 2, 3, 4, 4, 5]
# target = 2
# Output: 3

def count_occurrences(arr, target):
    low, high = 0, len(arr) - 1

    first_occurence = -1
    while low <= high:
        mid = (high+low) // 2
        if arr[mid] == target:
            high = mid - 1
            first_occurence = mid
        elif arr[mid] > target:
            high = mid - 1
        else: 
            low = mid + 1
    las_occurence = len(s)
    while low <= high:
        mid = (high+low) // 2
        if arr[mid] == target:
            low = mid + 1
            last_occurence = mid
        elif arr[mid] > target:
            high = mid - 1
        else: 
            low = mid + 1

    return las_occurence - first_occurence + 1
    
# Question: Valid Anagram
#
# Given two strings s and t, determine whether
# they contain exactly the same characters
# with the same frequencies.
#
# Use your custom HashTable.
# Do not use Python dictionaries or sorting.
#
# Expected time complexity: O(n) average.
#
# Example:
# s = "listen"
# t = "silent"
# Output: True

def is_anagram(s, t):
    if lenghs not equal then returnFalse

    ht1 = hash(len)
    ht2 same thing

    for i in range(len of either):
        char1 = s[i]
        char2 = t[i]

        if ht1.search(char1):
            if ht1.get(char1) != char2:
                return False
        
        same for ht2 and char2

        then ht1.hash_insert(char1) same for char 2

    return True

print(is_anagram("listen", "silent"))  # True
print(is_anagram("hello", "world"))    # False
print(is_anagram("aabb", "abab"))       # True
print(is_anagram("aab", "abb"))         # False
