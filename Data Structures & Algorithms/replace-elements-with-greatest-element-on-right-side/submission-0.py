class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        maxElm = arr[-1]
        arr[-1]=-1
        for i in range(len(arr)-2,-1,-1):
            elm = arr[i]
            arr[i] = maxElm
            if elm > maxElm:
                maxElm=elm

        return arr

