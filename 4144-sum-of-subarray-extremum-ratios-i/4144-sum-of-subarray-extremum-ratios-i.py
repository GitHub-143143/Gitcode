class Solution:
    def extremumRatioSum(self, nums: list[int]) -> float:
        sums = 0
        for i in range(len(nums)):
            for j in range(i,len(nums)):
                a = nums[i:j+1]
                sums += max(a)/min(a)
        return sums
        