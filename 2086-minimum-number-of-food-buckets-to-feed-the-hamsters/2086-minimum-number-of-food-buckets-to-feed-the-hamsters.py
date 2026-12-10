class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        hamsters=list(hamsters)
        for i in range(len(hamsters)):
            if hamsters[i]=='H':
                if i>0 and hamsters[i-1]=='B':
                    continue
                if i+1<len(hamsters) and hamsters[i+1]=='.':
                    hamsters[i+1]='B'
                elif i>0 and hamsters[i-1]=='.':
                    hamsters[i-1]='B'
                else:
                    return -1
        return hamsters.count('B')