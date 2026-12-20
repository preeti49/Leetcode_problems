class Solution(object):
    def reverseVowels(self, s):
        """
        :type s: str
        :rtype: str
        """
        vowels = set("AEIOUaeiou")
        chars = list(s)
        first, last = 0, len(chars) - 1

        while first < last:
            while first < last and chars[first] not in vowels:
                first += 1
            while first < last and chars[last] not in vowels:
                last -= 1

            chars[first], chars[last] = chars[last], chars[first]
            first += 1
            last -= 1

        return "".join(chars)
