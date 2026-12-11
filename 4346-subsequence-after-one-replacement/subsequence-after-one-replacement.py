class Solution(object):
    def canMakeSubsequence(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        n,m = len(s), len(t)
        if n > m:
            return False
        no_rep = 0
        one_rep = 0

        for ch in t:
            if one_rep < n and s[one_rep] == ch:
                one_rep += 1

            if no_rep < n:
                one_rep = max(one_rep, no_rep + 1)

            if one_rep == n:
                return True

            if no_rep < n and s[no_rep] == ch:
                no_rep += 1
        return one_rep == n
        