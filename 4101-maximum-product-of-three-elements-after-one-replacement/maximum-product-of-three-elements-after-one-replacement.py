class Solution(object):
    def maxProduct(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        BOUND = 100000
        s = sorted(nums)

        max_two_pos = max(s[-1] * s[-2], s[0] * s[1])
        min_two_neg = s[0] * s[-1]

        candidates = [
            s[-1] * s[-2] * s[-3],
            s[0] * s[1] * s[-1],
            max_two_pos * BOUND,
            min_two_neg * (-BOUND),
        ]
        return max(candidates)