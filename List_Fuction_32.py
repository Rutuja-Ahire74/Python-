# List Fuction

lis = []

# Add an elemment into list at the end
# use append fuction

lis.append("A")
lis.append("B")
lis.append("C")
lis.append("D")
lis.append("E")
lis.append("D")

print(lis)

#to Remove Elemet in a list
#use Remove Fuction
# Remove Fuction Deleted First Appearance of thr element

lis.remove("D")
print(lis)

#use pop fuction
#Remove Fuction deletd the element at give Index
lis.pop(4)
print(lis)

#Update Elemet in list
#We  need Listname[Index of the the element that nedds to be update] = new value

lis[3] = "D"
print(lis)
