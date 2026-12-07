class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        first=[]
        second=[]
        for ch in s:
            if ch !="#":
                first.append(ch)
            elif first:
                first.pop()
        
        for ch in t:
            if ch !="#":
                second.append(ch)
            elif second:
                second.pop()
        if first==second:
            return True
        else:
            return False