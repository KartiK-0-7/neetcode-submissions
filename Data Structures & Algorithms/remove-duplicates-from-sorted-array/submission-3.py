class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        write=0
        seek=0
        n=len(nums)-1
        if not nums:
            return 0
        while(seek<n):
            seek+=1
            if(nums[write]!=nums[seek]):
                nums[write+1]=nums[seek]
                write+=1


        return write+1

        
        