class Solution(object):
    def toggleLightBulbs(self, bulbs):
        """
        :type bulbs: List[int]
        :rtype: List[int]
        """
        is_on = [False] * 101
        
        for bulb in bulbs:
            is_on[bulb] = not is_on[bulb]
            
        return [i for i in range(1, 101) if is_on[i]]