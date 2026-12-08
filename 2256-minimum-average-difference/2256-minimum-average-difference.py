class Solution:
    def minimumAverageDifference(self, nums: List[int]) -> int:
        n = len(nums)
        total = sum(nums)

        prefix = 0
        best = float("inf")
        answer = 0

        for i, num in enumerate(nums):
            prefix += num
            leftAvg = prefix // (i + 1)
            rightAvg = 0 if i == n - 1 else (total - prefix) // (n - i - 1)
            diff = abs(leftAvg - rightAvg)

            if diff < best:
                best = diff
                answer = i

        return answer