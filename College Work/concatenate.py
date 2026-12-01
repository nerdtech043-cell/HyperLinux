string_1 = input("Enter the first string: ") 
string_2 = input("Enter the second string: ") 

middle_1 = (len(string_1)) // 2 
middle_2 = (len(string_2)) // 2

concatenated_string = string_1[0:middle_1] + string_2[middle_2:] 
print(concatenated_string) 