class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        n = len(s)
        maxlen = 0
        hash_arr = [0] * 26
        maxf = 0
        l =  0
        for r in range(n):
            index = ord(s[r]) - ord('A')
            hash_arr[index] += 1
            maxf = max(maxf, hash_arr[index])
            while (r - l + 1)- maxf > k:
                hash_arr[ord(s[l]) - ord('A')] -= 1
                l += 1 
            maxlen = max(maxlen, r-l+1)
        return maxlen
        