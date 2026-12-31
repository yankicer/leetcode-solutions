class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        Map = {}
        for i in range(len(arr)):
            value = arr[i]
            if value not in Map:
                Map[value] = 1
            else:
                Map[value] += 1
        
        count = 0
        for key in Map:
            if Map[key] == 1:
                count += 1
                if count == k:
                    return key
        return ""