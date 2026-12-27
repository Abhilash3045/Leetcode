class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        dict={}
        for i in bulbs:
            dict[i]=dict.get(i,0)+1
        return sorted([i for i,j in dict.items() if j%2==1])