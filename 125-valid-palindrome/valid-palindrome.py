class Solution(object):
    def isPalindrome(self, s):
        
        i = 0
        j = len(s) - 1
        while i<j:
            a = s[i]
            b = s[j]

            if not a.isalnum():
                i += 1
                continue

            if not b.isalnum():
                j -= 1
                continue

            if a.lower() != b.lower():
                return False


            i = i + 1
            j = j-1

        return True   
        """
        :type s: str
        :rtype: bool
        """
        