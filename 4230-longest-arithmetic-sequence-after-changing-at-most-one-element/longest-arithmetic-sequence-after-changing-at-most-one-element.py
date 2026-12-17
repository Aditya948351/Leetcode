class Solution(object):
    def longestArithmetic(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)
        if n <= 2:
            return n

        left = [2] * n
        right = [2] * n
        left[0] = 1
        right[n - 1] = 1

        ans = 2
        for i in range(2, n):
            if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                left[i] = left[i - 1] + 1
            if left[i] > ans:
                ans = left[i]

        for i in range(n - 3, -1, -1):
            if nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]:
                right[i] = right[i + 1] + 1
            if right[i] > ans:
                ans = right[i]

        if ans == n:
            return n

        ans = min(n, ans + 1)

        for i in range(n):
            if i > 0 and left[i - 1] + 1 > ans:
                ans = left[i - 1] + 1

            if i + 1 < n and right[i + 1] + 1 > ans:
                ans = right[i + 1] + 1

            if 0 < i < n - 1:
                span = nums[i + 1] - nums[i - 1]
                if span % 2 == 0:
                    diff = span // 2
                    length = 3
                    if i > 1 and (nums[i - 1] - nums[i - 2]) == diff:
                        length += left[i - 1] - 1
                    if i + 2 < n and (nums[i + 2] - nums[i + 1]) == diff:
                        length += right[i + 1] - 1
                    if length > ans:
                        ans = length
        return ans