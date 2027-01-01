class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        def distance(point):
            x, y = point[0], point[1]
            return math.sqrt((x)**2 + (y)**2)

        def quickSort(arr, s, e):
            if(e - s + 1) <= 1:
                return arr 
            pivot = arr[e]
            left = s
            for i in range(s, e):
                if distance(arr[i]) < distance(pivot):
                    arr[left], arr[i] = arr[i], arr[left]
                    left += 1
            arr[e], arr[left] = arr[left], arr[e]
            
            # quick select :
            if(k < left) :
                quickSort(arr, s, left - 1)
            elif(k > left) :
                quickSort(arr, left + 1, e)
            else :
                return arr
            return arr

        quickSort(points, 0, len(points)-1)
        return points[:k]


