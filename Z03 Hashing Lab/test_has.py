# Q1: Valid Anagram (Easy)
# Return True if two strings contain exactly the same
# characters with the same frequencies.
# Example: "anagram", "nagaram" -> True
# Example: "rat", "car" -> False

def is_anagram(s, t):

    if s != t:
        return False

    ht1 = HashTable(len(s))
    ht2 = HashTable(len(s))
    for char in s:
        ht1.hash_insert(char)
    for char in t:
        ht2.hash_insert(char)
    
    for char in s:
        if ht1.hash_get(char) != ht2.hash_get(char):
            return False
    return True

def is_anagram(s, t):
    if len(s) != len(t):
        return False

    ht = HashTable()

    # Count characters in s
    for char in s:
        ht.hash_insert(char)

    # Subtract characters in t
    for char in t:
        if not ht.hash_search:
            return False

        ht.hash_insert(char, -1)

        if ht.hash_get(char) < 0:
            return False

    return True




# Q2: Isomorphic Strings (Easy)
# Check whether each character in s maps to exactly
# one character in t, and vice versa.
# Example: "egg", "add" -> True
# Example: "foo", "bar" -> False

def is_isomorphic(s, t):

    if len(s) != len(t):
        return False

    ht1 = HashTable(len(s))
    ht2 = HashTable(len(t))

    for i in range(len(s)):
        a, b = s[i], t[i]

        # Check mapping from s to t
        if ht1.hash_search(a):
            if ht1.hash_get(a) != b:
                return False
        else:
            ht1.hash_insert(a, b)

        # Check reverse mapping from t to s
        if ht2.hash_search(b):
            if ht2.hash_get(b) != a:
                return False
        else:
            ht2.hash_insert(b, a)

    return True




# Q3: Happy Number (Easy)
# Repeatedly replace n with the sum of the squares
# of its digits.
# Return True if it reaches 1, False if it cycles.
# Example: 19 -> True
# Example: 2 -> False

def is_happy(n):
    ht = HashTable()

    while n != 1:
        # Check if we've encountered this number before
        if ht.hash_search(n):
            return False

        ht.hash_insert(n)

        total = 0

        # Calculate sum of squared digits
        while n > 0:
            digit = n % 10
            total += digit ** 2
            n = n // 10

        # Update n instead of calling the function again
        n = total

    return True



# Q4: Group Anagrams (Medium)
# Group words that are anagrams of each other.
# Groups can be returned in any order.
# Example: ["eat","tea","tan","ate","nat","bat"]
# Output: [["eat","tea","ate"],["tan","nat"],["bat"]]

def group_anagrams(strs):
    pass


# Q5: Equal Row and Column Pairs (Medium)
# Count the number of row-column pairs that contain
# exactly the same elements in the same order.
# Example: [[3,2,1],[1,7,6],[2,7,7]] -> 1

def equal_pairs(grid):
    pass


# Q6: Longest Substring Without Repeating Characters (Medium)
# Return the length of the longest contiguous substring
# containing no repeated characters.
# Example: "abcabcbb" -> 3
# Example: "bbbbb" -> 1
# Example: "pwwkew" -> 3

def length_of_longest_substring(s):
    pass


# Q7: Top K Frequent Elements (Medium)
# Return the k most frequently occurring numbers.
# Answer can be in any order.
# Example: nums = [1,1,1,2,2,3], k = 2
# Output: [1,2]

def top_k_frequent(nums, k):
    pass


# Q8: 4Sum II (Medium/Hard)
# Given four arrays, count the number of index
# combinations (i,j,k,l) such that:
# nums1[i] + nums2[j] + nums3[k] + nums4[l] == 0
#
# Example:
# nums1 = [1,2]
# nums2 = [-2,-1]
# nums3 = [-1,2]
# nums4 = [0,2]
# Output: 2

def four_sum_count(nums1, nums2, nums3, nums4):
    pass