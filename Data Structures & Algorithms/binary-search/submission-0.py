class Solution:
    def search(self, nums: List[int], target: int) -> int:
        
        def BS(nums, target):
            left, right = 0, len(nums)-1
            while left <= right:
                middle = int((right+left)/2)
                if nums[middle] == target:
                    return middle
                elif nums[middle] < target:
                    left = middle + 1
                elif nums[middle] > target:
                    right = middle - 1
            return -1
        
        return BS(nums, target)