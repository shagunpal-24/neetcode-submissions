class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        n = len(s1)
        count1 = [0] * 26
        count2 = [0] * 26
        m = len(s2)
        l = 0
        if n > m:
            return False
        for char in s1:
            index = ord(char) - ord('a')
            count1[index] += 1
        for i in range(n):
            index = ord(s2[i]) - ord('a')
            count2[index] += 1
        if count1 == count2:
            return True
        for r in range(n,m):
            index = ord(s2[r]) - ord('a')
            count2[index] += 1
            index = ord(s2[l]) - ord('a')
            count2[index] -= 1

            l += 1
            if count1 == count2:
                return True
        return False
        