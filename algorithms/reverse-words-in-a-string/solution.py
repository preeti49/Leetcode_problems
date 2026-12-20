class Solution(object):
    def reverseWords(self, s):
        """
        :type s: str
        :rtype: str
        """
        
        s1 = s.split()
        
        return " ".join(reversed(s1))
