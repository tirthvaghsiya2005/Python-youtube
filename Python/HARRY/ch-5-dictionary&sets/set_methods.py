s = {1,2,3,4,5,6,7,8,9,10,"tirth"}
y = {3,2,1,10,20,30}
print(s,type(s))
#we are using set so it will not allow duplicate values

s.add(11) # this will add 11 to the set
print(s)

s = s.copy() # this will copy the set
print(s)

s.discard(1) # this will discard 1 from the set
print(s)

print(s.difference(y)) # this will give the difference of the set

print(s.difference_update(y)) # this will give the difference of the set and update the set

s.clear() # this will clear the set
print(s)