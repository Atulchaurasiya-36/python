# list creation

list=[1,3,5,6,8]
print(list)

# Access element by index
print(list[0])
print(list[4])
print(list[-1])#Accessing element using neg index

# list slicing
print(list[0:4])
print(list[0:3])

# list important methods
# append method->used to adds one element at the end 

fruits=["mango","orange","banana"]
print("before adding ")
print(fruits)
fruits.append("apple")
fruits.append("apple")
fruits.append("apple")
print("after adding ")
print(fruits)


# sort method->used to sort list in ascending order
fruits.sort()
print(fruits)

fruits.sort(reverse=True) # used to sort in descending order
print(fruits)

#reverse-> used reverse the list
fruits.reverse()
print(fruits)

print(fruits.count("apple")) #used to count the number of occurences of element


#insert -> used to insert element at specific index
fruits.insert(1,"litchi")
print(fruits)

#pop-> remove element at idx
fruits.pop(1)
print(fruits)

#remove-> remove the first occurence of element
fruits.remove("apple")
print(fruits)

#len-> used to find the length of list
print(len(fruits))

