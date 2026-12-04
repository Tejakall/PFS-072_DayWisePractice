##6. Identity Operators Demonstration
##Question: Write a Python program to create two different lists containing the same elements. Compare
##these lists using equality and identity operators. Then assign one list to another variable and repeat the
##comparison.
##Explain the difference between checking whether two lists have equal values and whether they refer to
##the same object.
##Concepts to Use:
##• Variables
##• List creation
##• List assignment
##• Equality operator (==)
##• Identity operators (is, is not)
##• id() function
##• Object references

print("Identity Operators Demonstration")

l1=[1,'str',2.3]
l2=[1,'str',2.3]

print("l1==l2:",l1==l2)
print("l1 is l2:",l1 is l2)
print("l1 is not l2:",l1 is not l2)

print("id of l1:",id(l1))
print("id of l2:",id(l2))

l3=l1
print("l3==l2:",l3==l2)
print("l3 is l2:",l3 is l2)
print("l3 is not l2:",l3 is not l2)

print("id of l3:",id(l3))
print("id of l3:",id(l2))

