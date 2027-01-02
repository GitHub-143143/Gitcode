class Solution:
    def secondHighest(self, s: str) -> int:
        digit = list()
        for i in s:
            if i.isdigit():
                digit.append(i)
        digit = sorted(set(digit))
        if len(digit) <= 1: return -1
        return int(digit[-2])
        