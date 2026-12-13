class Solution(object):
    def replaceDigits(self, s):
        """
        :type s: str
        :rtype: str
        """
        res = []
        for i, ch in enumerate(s):
            if i % 2 == 0:
                res.append(ch)
            else:
                shifted = chr(ord(s[i - 1]) + int(ch))
                res.append(shifted)
        return "".join(res)
        