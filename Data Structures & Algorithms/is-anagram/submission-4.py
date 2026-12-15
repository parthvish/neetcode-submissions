class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        ss=list(s)
        tt=list(t)
        lets={}
        lett={}
        for i in ss:
            if i in lets:
                lets[i]+=1
            else:
                lets[i]=1
        for j in tt:
            if j in lett:
                lett[j]+=1
            else:
                lett[j]=1

        print(f"s={lets}")
        print(f"t={lett}")

        if lett == lets:
            return True
        return False
    
        
