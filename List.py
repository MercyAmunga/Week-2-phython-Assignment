#Create an empty list called my_list
#Append the string "10, 20, 30, 40," to my_list
my_list = list()
my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)
#Print the contents of my_list
print(my_list)  # Output: [10, 20, 30, 40]

#Insert the value 15 at the second position in the list
my_list.insert(1, 15)
#Print the contents of my_list again
print(my_list)  # Output: [10, 15, 20, 30, 40]

#Extend my_list by appending another list containing 50 and 60
my_list.extend([50, 60,70])
#Print the contents of my_list again
print(my_list)  # Output: [10, 15, 20, 30, 40, 50, 60, 70]

#Remove the last element from my_list
my_list.pop()
#Print the contents of my_list again
print(my_list)  # Output: [10, 15, 20, 30, 40, 50, 60]

#sort my_list in ascending order
my_list.sort()
#Print the contents of my_list again
print(my_list)  # Output: [10, 15, 20, 30, 40, 50, 60]

#find the index of the value 30 in my_list
index_of_30 = my_list.index(30)
print(index_of_30)  # Output: 3




