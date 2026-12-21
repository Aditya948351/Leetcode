class Solution(object):
    def possiblyEquals(self, s1, s2):
        """
        :type s1: str
        :type s2: str
        :rtype: bool
        """
        n, m = len(s1), len(s2)
        memo = {}

        def parse_numbers(s, idx):

            res = []
            val = 0
            k = idx
            while k < len(s) and s[k].isdigit():
                val = val * 10 + int(s[k])
                k += 1
                res.append((val, k))
            return res

        def dfs(i, j, diff):
            state = (i, j, diff)
            if state in memo:
                return memo[state]

            if i == n and j == m:
                memo[state] = (diff == 0)
                return memo[state]

            if i < n and s1[i].isdigit():
                for val, ni in parse_numbers(s1, i):
                    if dfs(ni, j, diff + val):
                        memo[state] = True
                        return True
                memo[state] = False
                return False

            if j < m and s2[j].isdigit():
                for val, nj in parse_numbers(s2, j):
                    if dfs(i, nj, diff - val):
                        memo[state] = True
                        return True
                memo[state] = False
                return False

            ans = False
            if diff > 0:
                if j < m and dfs(i, j + 1, diff - 1):
                    ans = True
            elif diff < 0:
                if i < n and dfs(i + 1, j, diff + 1):
                    ans = True

            else:
                if i < n and j < m and s1[i] == s2[j] and dfs(i + 1, j + 1, 0):
                    ans = True

            memo[state] = ans
            return ans

        return dfs(0, 0, 0)