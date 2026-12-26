class Solution:
    def findWinners(self, matches: list[list[int]]) -> list[list[int]]:
        d={}
        for i,j in matches:
           if i not in d:
               d[i]=0
           if j not in d:
               d[j]=1
           else:
               d[j]+=1
        a=[]
        b=[]
        for i in d:
           if d[i] ==0:
                a.append(i)
           if d[i]==1:
                b.append(i)
        return [sorted(a),sorted(b)]          


            