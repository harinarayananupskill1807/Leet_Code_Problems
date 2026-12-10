class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        maping = {}
        n = len(nums)

        for i in range(n):
            maping[nums[i]] = i

        for j, k in operations:
            nums[maping[j]] = k
            maping[k] = maping[j]
        
        return nums