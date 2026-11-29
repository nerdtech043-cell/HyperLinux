n = int(input())
arr = list(map(int, input().split()))

total_moves = 0 

for i in range(1, len(arr)):
    if arr[i] < arr[i-1]:
        diff = arr[i-1] - arr[i] 
        arr[i] = arr[i] + diff 
        total_moves += diff 

print(total_moves)