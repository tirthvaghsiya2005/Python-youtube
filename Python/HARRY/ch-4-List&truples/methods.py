name=["banana","apple",0,9,8,7,"orange",1,2,3,4,5,6]
print(name) # ['banana', 'apple', 0, 9, 8, 7, 'orange', 1, 2, 3, 4, 5, 6]
name.append("grape") # add grape to the end of the list
print(name) # ['banana', 'apple', 0, 9, 8, 7, 'orange', 1, 2, 3, 4, 5, 6, 'grape']
 
list1 = [100,2,93,40,5]
# list1.sort() # sort the list in ascending order
# list1.reverse() # reverse the list
# list1.insert(2, 200) # insert 200 at index 2
# list1.pop(3) # remove the element at index 3
print(list1.pop(3)) # 40
list1.remove(93) # remove the first occurrence of 93
print(list1) # [100, 2, 5]
