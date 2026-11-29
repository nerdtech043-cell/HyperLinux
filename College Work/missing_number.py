n = int(input())
arr = list(map(int, input().split()))

sum1 = (n * (n + 1)) // 2
sum2 = sum(arr)

print(sum1 - sum2)