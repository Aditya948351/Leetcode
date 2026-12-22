class Solution(object):
    def minDeletion(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: int
        """
        freq = sorted(Counter(s).values())
        extra = len(freq) - k
        if extra <= 0:
            return 0
        return sum(freq[:extra])