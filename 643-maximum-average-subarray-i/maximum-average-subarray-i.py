class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        total = 0

        for i in range(k):
            total+=nums[i]

        maximum = total

        for i in range(k, len(nums)):
            total = total - nums[i-k]  + nums[i]

            if total > maximum:
                maximum = total
        return maximum / k