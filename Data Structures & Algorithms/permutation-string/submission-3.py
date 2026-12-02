class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:

        target = Counter(s1)
        length = len(s1)

        l = 0

        window = Counter()

        for r in range(len(s2)):
            window[s2[r]] += 1
            if (r - l + 1) > length:
                window[s2[l]] -= 1
                l += 1
            if window == target:
                return True
        
        return False