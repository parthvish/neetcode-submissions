class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen={}
        for i, j in enumerate(nums):
            if not seen:
                seen[j]=i
            else:
                x=target-nums[i]
                if x in seen.keys():
                    y=[]
                    y.append(seen.get(x))
                    if y[0]!=i:
                        return [y[0],i]
                    else:
                        return [y[1],i]
                seen[j]=i
            
            

            

        