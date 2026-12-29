class Solution:
    def matrixSum(self, nums: List[List[int]]) -> int:
        sums = 0
        for i in range(len(nums)):
            nums[i].sort(reverse=True)
        for j in range(len(nums[0])):
            mat = []
            for k in range(len(nums)):
                mat.append(nums[k][j])
            sums += max(mat)
        return sums
        