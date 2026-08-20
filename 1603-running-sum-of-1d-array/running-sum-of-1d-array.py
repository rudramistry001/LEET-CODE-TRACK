class Solution:
    def runningSum(self, nums: List[int]) -> List[int]:
        # Start the loop from index 1, since the first number never changes
        for i in range(1, len(nums)):
            # Add the previous number to the current number
            nums[i] += nums[i-1]
            
        return nums