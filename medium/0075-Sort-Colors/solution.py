from typing import List


class Solution:
    def sortColors(self, nums: List[int]) -> None:
        if len(nums) == 1:
            return
        if len(nums) == 2:
            if nums[0] > nums[1]:
                (nums[1], nums[0]) = (nums[0], nums[1])
                return
        result = self.merge_sort(nums)
        for i in range(len(nums)):
            nums[i] = result[i]
        return

    def merge(self, left, right):
        result = []
        i = j = 0
        while i < len(left) and j < len(right):
            if left[i] <= right[j]:
                result.append(left[i])
                i += 1
            else:
                result.append(right[j])
                j += 1
        result.extend(left[i:])
        result.extend(right[j:])
        return result

    def merge_sort(self, arr):
        if len(arr) <= 1:
            return arr

        mid = len(arr) // 2
        left = self.merge_sort(arr[:mid])
        right = self.merge_sort(arr[mid:])

        return self.merge(left, right)


test1 = Solution().sortColors([2, 0, 2, 1, 1, 0])
