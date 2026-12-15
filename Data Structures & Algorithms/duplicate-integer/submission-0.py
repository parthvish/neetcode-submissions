class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        new=[]
        print(len(nums))
        for i in range(len(nums)):
            print(nums[i])
            if nums[i] not in new:
                new.append(nums[i])
            else:return True
        return False
            

        