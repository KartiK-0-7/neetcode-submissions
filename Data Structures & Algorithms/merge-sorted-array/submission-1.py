class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        for i in range(n):
            nums1.pop()
        p1=len(nums1)-1
        p2=len(nums2)-1
        while p2>=0:
            if(p1>=0 and nums1[p1]>nums2[p2]):
                p1-=1
            else:
                nums1.insert(p1+1,nums2[p2])
                p2-=1


            
            
        

        


        