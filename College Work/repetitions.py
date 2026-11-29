dna = input() 
current_streak = 1
max_streak = 1 

for i in range(1, len(dna)):
    if dna[i] == dna[i-1]:
        current_streak += 1

    else:
        current_streak = 1 

    if current_streak > max_streak:
        max_streak = current_streak 

print(max_streak)