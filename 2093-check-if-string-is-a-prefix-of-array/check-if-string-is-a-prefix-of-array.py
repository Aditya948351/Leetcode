class Solution(object):
    def isPrefixString(self, s, words):
        """
        :type s: str
        :type words: List[str]
        :rtype: bool
        """
        prefix = ""
        for w in words:
            prefix += w
            if prefix == s:
                return True
                
            if len(prefix) >= len(s) or not s.startswith(prefix):
                return False
        return False