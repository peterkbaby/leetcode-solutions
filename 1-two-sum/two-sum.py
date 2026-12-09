class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        # count={}
        # for num in nums:
        #     if num not in count:
        #         count[num] = 1
        #     else:
        #         count[num] += 1
            
        # for 

        # for i in range(len(nums)):
        #     for j in range(len(nums)-1):
        #         if nums[i] + nums[j] == target and i != j:
        #             return [i,j]

        seen = {}
        for i in range(len(nums)):
            needed = target - nums[i]

            if needed in seen:
                return [i,seen[needed]]
            else:
                seen[nums[i]] = i