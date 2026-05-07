def selection_sort(arr):
    n = len(arr)

    for i in range (n):
        min_index = i

        for j in range (i+1, n):
            if arr[j] < arr[min_index]:
                min_index=j

        arr[i],arr[min_index] = arr[min_index], arr[i]
    return arr

arr = [23,11,54,32,34,21,23,65,67,54]
print("selection sort = ", selection_sort(arr)) 
