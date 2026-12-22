class Solution(object):
    def minDeletion(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: int
        """
        freq = sorted(Counter(s).values())
        excess = len(freq) - k
        if excess <= 0:
            return 0
        return sum(freq[:excess])