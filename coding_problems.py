# Coding Problems :  

# 1. Reverse a string without built-in methods : 

def reverse_string(s):
    s = list(s)
    left, right = 0, len(s) - 1
    while left < right:
        s[left], s[right] = s[right], s[left]
        left += 1
        right -= 1
    return ''.join(s)

print(reverse_string("python is best"))
# ---------------------------------------------------------------------------

# 2. Find duplicates in a list.

def find_duplicate(nums):
    seen = set()
    duplicates = set()
    for num in nums:
        if num in seen:
            duplicates.add(num)
        else:
            seen.add(num)
    return list(duplicates)

print(find_duplicate([1, 2, 1, 3, 2, 5, 7]))
# -----------------------------------------------------------------------------

# 3. Check if two strings are anagrams.

def check_anagram(s1, s2):
    return sorted(s1) == sorted(s2)

print(check_anagram("net", "ten"))
# --------------------------------------------------------------------------------

# 4. Group anagrams from list of strings.

from collections import defaultdict

def group_anagram(words):
    groups = defaultdict(list)
    for word in words:
        key = ''.join(sorted(word))
        groups[key].append(word)
    return list(groups.values())

print(group_anagram(["eat", "tea", "tan", "ate", "nat", "bat"]))
# ----------------------------------------------------------------------------------



