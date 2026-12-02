class Solution(object):
    def nthUglyNumber(self, n, a, b, c):
        """
        :type n: int
        :type a: int
        :type b: int
        :type c: int
        :rtype: int
        """
        # GCD and LCM of (a, b)
        x, y = a, b
        while y:
            x, y = y, x % y
        ab = (a * b) // x

        # GCD and LCM of (b, c)
        x, y = b, c
        while y:
            x, y = y, x % y
        bc = (b * c) // x

        # GCD and LCM of (a, c)
        x, y = a, c
        while y:
            x, y = y, x % y
        ac = (a * c) // x

        # GCD and LCM of (ab, c) -> gives LCM(a, b, c)
        x, y = ab, c
        while y:
            x, y = y, x % y
        abc = (ab * c) // x

        # Binary search directly using the inclusion-exclusion formula
        low = 1
        high = 2 * (10 ** 9)

        while low < high:
            mid = (low + high) // 2
            count = (
                (mid // a) + (mid // b) + (mid // c)
                - (mid // ab) - (mid // bc) - (mid // ac)
                + (mid // abc)
            )
            if count < n:
                low = mid + 1
            else:
                high = mid

        return low
        