class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        dict={}
        l1=[]
        l2=[]
        for i in s.split():
            l2.append(i)
        for j in pattern:
            l1.append(j)
        if len(l1)==len(l2):
            i1=0
            i2=0
            for k in range(len(l1)):
                if l1[i1] not in dict.values():
                    dict[l2[i2]]=l1[i1]
                i1=i1+1
                i2=i2+1
            l3=[]
            for k in l2:
                if k in dict.keys():
                    l3.append(dict[k])
            if l3 == l1:
                return True
            else:
                return False
                    
                

        else:
            return False
