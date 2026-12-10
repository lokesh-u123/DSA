class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        words=[]
        text=s.lower()
        word=s.split()
        words.append(word)
        for word in words:
            length=len(word[-1])
            
        return length
        