class Solution:
    def validStrings(self, n: int) -> List[str]:
        result=[]

        def callback(current):

            if len(current)==n:
                result.append(current)
                return
            callback(current+"1")
            if not current or current[-1]!="0":
                callback(current+"0")
        callback("")
        return result