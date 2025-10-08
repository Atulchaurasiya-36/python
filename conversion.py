# Type conversion is the process of converting one data type into another.

# Python provides two types of type conversion:
# Implicit Type Conversion  – done automatically by Python.
# Explicit Type Conversion  – done manually by the programmer.


# Implicit Type Conversion 
a =10
b=2.5
c=a+b # int + float → float
print(c) #12.5
print(type(c)) ## <class 'float'>


#Explicit Type Conversion
x=10
y=2.5
z= list( (x +  y,) )
print(z)
print(type(z))

i=10
j=2.5
k= int( (i +  j) )
print(k)
print(type(k))







