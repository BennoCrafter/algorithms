"""
2024
"""


class Solution:
    def isSubsequence(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        tested_s = ""

        for char in t:
            if char in s:
                tested_s += char

        return tested_s == s
