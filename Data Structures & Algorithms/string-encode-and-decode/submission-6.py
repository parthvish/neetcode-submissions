class Solution:

    def encode(self, strs: List[str]) -> str:
        if len(strs)>0:
            sc=""
            for i in range(len(strs)):
                x=strs[i]+"! !@#$%^&*^&*@@@! !"
                sc+=x
            return sc
        else:
            return "Empty"
    def decode(self, s: str) -> List[str]:
        if s != "Empty":
            lsst=list(s)
            lst=s.split("! !")
            lst.pop()
            for i in range(len(lst)):
                if i %2 == 0:
                    lst.remove("@#$%^&*^&*@@@")
            return lst
        else:
            go =[]
            return go
