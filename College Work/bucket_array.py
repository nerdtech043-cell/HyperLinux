def find_least_frequent():
    # Step-1: create the user-list 
    n = int(input("Enter the number of elements in the list: ")) 
    user_list = []

    for i in range(n):
        num = int(input(f"Enter the element for index {i}: ")) 
        user_list.append(num) 

    # Step-2: creating the bucket array and counting
    counts = [0] * 10 
    for num in user_list:
        counts[num] += 1 

    # Step-3: finding the least frequent 
    min_count = 999  
    for count in counts:
        if count > 0 and count < min_count:
            min_count = count 

    # Step-4: appending least_frequent number
    least_frequent_list = [] 
    for i in range(10):
        if counts[i] == min_count: 
            least_frequent_list.append(i) 

    # Step 5: Print the result
    if len(least_frequent_list) > 1:
        print("More than one least-frequent number")
    else:
        print(f"The least frequent number is {least_frequent_list[0]}")
        print(f"It appears {min_count} time(s).")

find_least_frequent()


         

    

