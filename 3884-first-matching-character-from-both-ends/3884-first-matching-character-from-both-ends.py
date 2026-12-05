class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        mini = float('inf')
        left = 0
        right = len(s)-1
        while left <= right:
            if s[left] == s[right]:
                mini = min(mini,left)
                break
            else:
                left += 1
                right -= 1
        if mini == float('inf'):
            return -1
        return mini
        