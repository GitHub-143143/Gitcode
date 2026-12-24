class Solution:
    def bulbSwitch(self, n: int) -> int:
        if n <= 1: return n
        return n // 2
        