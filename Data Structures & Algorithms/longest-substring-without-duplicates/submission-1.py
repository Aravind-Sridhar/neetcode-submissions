class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        start, longest = 0,0
        track = set()

        for end in range(len(s)):
            while s[end] in track:
                track.remove(s[start])
                start+=1
            track.add(s[end])
        
            longest = max(longest, ((end-start)+1))

        return longest
