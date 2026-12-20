class Solution:
    def countPairs(self, nums: List[int], target: int) -> int:
        # res = 0

        # for i in range(0, len(nums) - 1):
        #     for j in range(i+1, len(nums)):
        #         if nums[i] + nums[j] < target:
        #             res += 1
        
        # return res

        nums.sort()
        res = 0
        left = 0
        right = len(nums) - 1

        while left < right:

            if nums[left] + nums[right] < target:
                res += right - left
                left += 1
            else:
                right -= 1
        
        return res