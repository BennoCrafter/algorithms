"""
2024
"""


class Solution:
    def mergeAlternately(self, word1, word2):
        """
        :type word1: str
        :type word2: str
        :rtype: str
        """
        merged_string = ""

        i, j = 0, 0
        while i < len(word1) or j < len(word2):
            if i < len(word1):
                merged_string += word1[i]
                i += 1
            if j < len(word2):
                merged_string += word2[j]
                j += 1

        return merged_string
