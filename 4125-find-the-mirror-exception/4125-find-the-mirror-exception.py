class Solution:
    def findMirrorException(self, nums: list[int]) -> int:
        for i in nums:
            b = int(str(i)[::-1])
            if b not in nums:
                return i
        return -1        