class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        unique = set()
        length = 0
        l = 0



        for char in range(len(s)):
            if s[char] in unique:
                while s[char] in unique:
                    unique.remove(s[l])
                    l += 1

            unique.add(s[char])
            length = max(length, len(unique))

        return length
            

        