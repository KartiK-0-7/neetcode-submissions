class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        ana={}

        for x in strs:
            occur=[0]*26
            for i in range(len(x)):
                occur[ord(x[i])-ord("a")]+=1
            if tuple(occur) in ana.keys():
                ana[tuple(occur)].append(x)
            else:
                ana[tuple(occur)]=[x]
        l=[]
        for x,y in ana.items():
            l.append(y)

        return l
            
