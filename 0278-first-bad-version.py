# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:
        if n == 1:
            if isBadVersion(1):
                return 1

        # Use Binary Search
        bottom, top = 1, n
        index = 999999999 # Placeholder value for index
        while bottom <= top:
            middle = (top + bottom) // 2
            if isBadVersion(middle):
                index = middle
                top = middle - 1
            else:
                bottom = middle + 1
        return index