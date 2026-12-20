class Solution(object):
    def calculateScore(self, word, chars, limits):
        """
        :type word: str
        :type chars: str
        :type limits: List[int]
        :rtype: int
        """
        remaining = {c: lim for c, lim in zip(chars, limits)}
        score = 0

        for ch in word:
            if remaining.get(ch, 0) > 0:
                score += 1
                remaining[ch] -= 1

        return score 
        