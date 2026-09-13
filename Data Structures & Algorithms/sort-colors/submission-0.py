class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        i=0
        j=0
        k=len(nums)-1
        while(j<=k):
            if(nums[j]==0):
                temp=nums[i]
                nums[i]=0
                nums[j]=temp
                i+=1
                j=i
            elif(nums[j]==2):
                temp=nums[k]
                nums[k]=2
                nums[j]=temp
                k-=1
                j=i
            else:
                j+=1